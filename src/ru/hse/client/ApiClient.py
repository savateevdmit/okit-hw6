import os
import re
import shutil

# The standard library subprocess module is used only for the system ping utility.
import subprocess  # nosec B404
from pathlib import Path

import requests
from requests.exceptions import ConnectionError, RequestException, Timeout

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationResponse import OperationResponse


class ApiClient(IAccountDataSource, IAuthorizationSource):
    def __init__(self, url: str):
        self.connection_uri = url

    def withdraw(self, login: str, session: int, balance: float) -> OperationResponse:
        return self._post(
            "/account/withdraw", {"login": login, "session": session, "amount": balance}
        )

    def deposit(self, login: str, session: int, amount: float) -> OperationResponse:
        return self._post(
            "/account/deposit", {"login": login, "session": session, "amount": amount}
        )

    def get_balance(self, login: str, session: int) -> OperationResponse:
        return self._post("/account/balance", {"login": login, "session": session})

    def register(self, login: str, password: str) -> OperationResponse:
        return self._post("/register", {"login": login, "password": password})

    def login(self, login: str, password: str) -> OperationResponse:
        return self._post("/login", {"login": login, "password": password})

    def logout(self, login: str, active_session: int) -> OperationResponse:
        return self._post(
            "/account/logout", {"login": login, "session": active_session}
        )

    def _post(self, path: str, data: dict[str, str | int | float]) -> OperationResponse:
        try:
            response = requests.post(
                f"{self.connection_uri}{path}", json=data, timeout=(3.05, 10)
            )
            response.raise_for_status()
        except (ConnectionError, Timeout) as error:
            return OperationResponse(OperationResponse.CONNECTION_ERROR, str(error))
        except RequestException as error:
            return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(error))
        return OperationResponse.from_string(response.text)

    def ping(self, host: str, retry_count: int) -> bool:
        if not re.fullmatch(r"[a-zA-Z0-9:][a-zA-Z0-9.:%_-]*", host):
            return False
        ping_program = shutil.which("ping.exe" if os.name == "nt" else "ping")
        if ping_program is None:
            return False
        count_option = "-n" if os.name == "nt" else "-c"
        command = [str(Path(ping_program).resolve()), count_option, "1", host]
        return any(self._ping_once(command) for _ in range(max(1, retry_count)))

    @staticmethod
    def _ping_once(command: list[str]) -> bool:
        try:
            # The executable is found on PATH and host is one validated argument.
            result = subprocess.run(  # nosec B603
                command, capture_output=True, timeout=5, check=False
            )
        except (OSError, subprocess.TimeoutExpired):
            return False
        return result.returncode == 0
