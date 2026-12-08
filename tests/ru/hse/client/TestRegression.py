import os
from pathlib import Path
from subprocess import CompletedProcess
from unittest.mock import create_autospec, patch

import pytest
import requests

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.ApiClient import ApiClient
from ru.hse.client.Client import Client


@pytest.fixture
def client_sources():
    auth = create_autospec(IAuthorizationSource, instance=True)
    auth.login.return_value = OperationResponse(OperationResponse.SUCCEED, 17)
    auth.logout.return_value = OperationResponse.SUCCEED_RESPONSE
    data = create_autospec(IAccountDataSource, instance=True)
    return Client(auth, data), auth, data


@pytest.mark.parametrize(
    ("name", "args"),
    [("get_balance", ()), ("deposit", (2.0,)), ("withdraw", (2.0,))],
)
def test_logout_invalidates_local_session_before_any_data_request(
    client_sources, name, args
):
    client, auth, data = client_sources
    account = client.login("tester", "example")
    assert client.logout(account)
    auth.logout.assert_called_once_with("tester", 17)

    with pytest.raises(OperationException) as error:
        getattr(client, name)(account, *args)
    assert error.value.response.code == OperationResponse.NOT_LOGGED
    assert account.get_active_session() is None
    assert not data.mock_calls


def test_stale_account_cannot_log_out_new_session(client_sources):
    client, auth, data = client_sources
    old_account = client.login("tester", "example")
    assert client.logout(old_account)
    auth.login.return_value = OperationResponse(OperationResponse.SUCCEED, 18)
    current_account = client.login("tester", "example")

    with pytest.raises(OperationException) as error:
        client.logout(old_account)
    assert error.value.response.code == OperationResponse.NOT_LOGGED
    auth.logout.assert_called_once_with("tester", 17)
    assert current_account.get_active_session() == 18


def test_logout_connection_error_keeps_session_for_retry(client_sources):
    client, auth, data = client_sources
    account = client.login("tester", "example")
    auth.logout.side_effect = [
        OperationResponse.CONNECTION_ERROR_RESPONSE,
        OperationResponse.SUCCEED_RESPONSE,
    ]
    data.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, 1.0)

    with pytest.raises(OperationException) as error:
        client.logout(account)
    assert error.value.response.code == OperationResponse.CONNECTION_ERROR
    assert client.get_balance(account) == 1.0
    data.get_balance.assert_called_once_with("tester", 17)
    assert client.logout(account)
    assert [call.args for call in auth.logout.call_args_list] == [("tester", 17)] * 2


def test_duplicate_registration_preserves_the_server_error(client_sources):
    client, auth, _ = client_sources
    duplicate = OperationResponse(OperationResponse.ALREADY_INITIATED, "existing user")
    auth.register.return_value = duplicate

    with pytest.raises(OperationException) as error:
        client.register("tester", "example")
    auth.register.assert_called_once_with("tester", "encoded_example")
    assert error.value.response is duplicate
    assert str(error.value) == "ACCOUNT WAS ALREADY INITIATED[existing user]"


@pytest.mark.parametrize("operation", ["withdraw", "deposit"])
def test_money_request_keeps_tls_verification_and_parses_success(operation):
    api = ApiClient("https://example.test")
    http_response = requests.Response()
    http_response.status_code = 200
    http_response._content = b"0|1|ack"
    with patch("requests.post", return_value=http_response) as post:
        result = getattr(api, operation)("tester", 17, 8.5)
    assert result.code == OperationResponse.SUCCEED
    assert result.body == "ack"
    assert post.call_count == 1
    assert post.call_args.args == (f"https://example.test/account/{operation}",)
    assert post.call_args.kwargs["json"] == {
        "login": "tester",
        "session": 17,
        "amount": 8.5,
    }
    assert post.call_args.kwargs.get("verify", True) is True
    assert post.call_args.kwargs["timeout"] == (3.05, 10)


def test_money_request_does_not_repeat_after_timeout():
    api = ApiClient("https://example.test")
    with patch("requests.post", side_effect=requests.exceptions.ReadTimeout) as post:
        result = api.withdraw("tester", 17, 2.0)
    assert result.code == OperationResponse.CONNECTION_ERROR
    post.assert_called_once()


def test_ping_uses_one_host_argument_and_retries():
    executable = str(Path("ping").resolve())
    with (
        patch("shutil.which", return_value=executable),
        patch(
            "subprocess.run",
            side_effect=[CompletedProcess([], 1), CompletedProcess([], 0)],
        ) as run,
    ):
        assert ApiClient("https://example.test").ping("127.0.0.1", 2)

    assert run.call_count == 2
    for call in run.call_args_list:
        assert call.args == (
            [executable, "-n" if os.name == "nt" else "-c", "1", "127.0.0.1"],
        )
        assert call.kwargs.get("shell", False) is False


@pytest.mark.parametrize(
    ("body", "encoded"),
    [
        (
            17,
            "rO0ABXNyAA5qYXZhLmxhbmcuTG9uZzuL5JDMjyPfAgABSgAFdmFsdWV4cgAQamF2YS5sYW5nLk51"
            "bWJlcoaslR0LlOCLAgAAeHAAAAAAAAAAEQ==",
        ),
        (
            15.25,
            "rO0ABXNyABBqYXZhLmxhbmcuRG91YmxlgLPCSilr+wQCAAFEAAV2YWx1ZXhyABBqYXZhLmxhbmcu"
            "TnVtYmVyhqyVHQuU4IsCAAB4cEAugAAAAAAA",
        ),
    ],
)
def test_numeric_body_matches_java_object_output_stream(body, encoded):
    # These bytes were generated with Java 17 ObjectOutputStream.
    wire = f"0|2|{encoded}"
    assert OperationResponse(OperationResponse.SUCCEED, body).to_result_string() == wire
    decoded = OperationResponse.from_string(wire)
    assert decoded.code == OperationResponse.SUCCEED
    assert type(decoded.body) is type(body)
    assert decoded.body == body
