import os
import shutil
import subprocess
import time
from pathlib import Path
from tempfile import TemporaryFile
from types import SimpleNamespace
from unittest.mock import Mock, patch
from uuid import uuid4

import pytest
import requests

from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.Client import Client


def _wait_ready(process, url: str, timeout_s: float = 12.0) -> None:
    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline and process.poll() is None:
        # Javalin binds the port before adding routes. Balance is added last.
        try:
            response = requests.post(
                f"{url}/account/balance",
                json={"login": "__readiness_probe__", "session": 0},
                timeout=0.5,
            )
        except requests.exceptions.RequestException:
            time.sleep(0.1)
            continue
        if response.status_code == 200 and response.text.split("|", 1)[0] == str(
            OperationResponse.NOT_LOGGED
        ):
            return
        time.sleep(0.1)
    raise RuntimeError(f"The Java test server did not register its routes on {url}")


def _stop_server(process) -> None:
    try:
        process.communicate("stop\n", timeout=5)
    except subprocess.TimeoutExpired:
        process.terminate()
        try:
            process.communicate(timeout=3)
        except subprocess.TimeoutExpired:
            process.kill()
            process.communicate()


@pytest.fixture(scope="module")
def server_url(tmp_path_factory):
    external_url = os.getenv("SERVER_URL")
    if external_url:
        yield external_url
        return

    java = shutil.which("java")
    if java is None:
        pytest.fail("The system tests require Java 17")
    jar_path = Path(__file__).resolve().parents[4] / "server" / "HomeTask04Java.jar"
    work_dir = tmp_path_factory.mktemp("java-server")

    with TemporaryFile(mode="w+b") as output:
        process = subprocess.Popen(
            [str(Path(java).resolve()), "-jar", str(jar_path)],
            cwd=work_dir,
            stdin=subprocess.PIPE,
            stdout=output,
            stderr=subprocess.STDOUT,
            text=True,
        )
        try:
            url = "http://127.0.0.1:7000"
            _wait_ready(process, url)
            yield url
        except RuntimeError as error:
            output.seek(0)
            raise RuntimeError(output.read().decode(errors="replace")) from error
        finally:
            _stop_server(process)


def test_readiness_waits_for_balance_handler():
    process = Mock(poll=lambda: None)
    responses = [
        SimpleNamespace(status_code=404, text="Not Found"),
        SimpleNamespace(status_code=200, text="2|1|Not logged"),
    ]
    with patch("requests.post", side_effect=responses) as post, patch("time.sleep"):
        _wait_ready(process, "http://127.0.0.1:7000")

    assert post.call_count == 2


class TestServerClientSystem:
    def test_client_register_success(self, server_url):
        client = Client(server_url, None)
        account = client.register(f"register_{uuid4().hex}", "somePassword")
        assert account is not None
        assert account.active_session is not None
        assert client.logout(account)

    def test_client_login_success(self, server_url):
        client = Client(server_url, None)
        login = f"relogin_{uuid4().hex}"
        account = client.register(login, "somePassword")
        assert account is not None
        assert client.logout(account)

        account = client.login(login, "somePassword")
        assert account is not None
        assert account.active_session is not None
        assert client.logout(account)

    def test_client_withdraw_updates_balance(self, server_url):
        client = Client(server_url, None)
        account = client.register(f"balance_{uuid4().hex}", "somePassword")
        assert account is not None
        assert client.get_balance(account) == 0.0
        assert client.deposit(account, 20.25) == 20.25
        assert client.withdraw(account, 5.0) == 15.25
        assert client.get_balance(account) == 15.25
        assert client.logout(account)
