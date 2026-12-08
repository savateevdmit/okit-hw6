from collections import deque
from collections.abc import Callable
from threading import Lock

from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse


class AccountManager:
    def __init__(
        self,
        serv: IAuthorizationSource | None,
        server_accounts_data: IAccountDataSource | None,
    ):
        self.server_auth_data: IAuthorizationSource
        self.server_accounts_data: IAccountDataSource
        self.exceptions_list: deque[OperationException] = deque()
        self.accounts_lock = Lock()
        self.exceptions_lock = Lock()
        self.active_accounts: dict[str, Account] = {}
        self.init(serv, server_accounts_data)

    @staticmethod
    def get_encoded_password(password: str | None = None) -> str | None:
        return f"encoded_{password}" if password else None

    def init(
        self,
        auth_source: IAuthorizationSource | None,
        data_source: IAccountDataSource | None,
    ) -> None:
        if hasattr(self, "server_auth_data"):
            raise OperationException(OperationResponse.ALREADY_INITIATED_RESPONSE)
        if not auth_source or not data_source:
            raise OperationException(OperationResponse.NULL_ARGUMENT_EXCEPTION)
        self.server_auth_data = auth_source
        self.server_accounts_data = data_source

    def register(self, login: str | None, password: str | None) -> Account | None:
        return self._authenticate(
            login,
            password,
            self.server_auth_data.register,
            OperationResponse.ALREADY_INITIATED,
            {OperationResponse.ALREADY_INITIATED, OperationResponse.ALREADY_LOGGED},
        )

    def login(self, login: str | None, password: str | None) -> Account | None:
        return self._authenticate(
            login,
            password,
            self.server_auth_data.login,
            OperationResponse.ALREADY_LOGGED,
            {
                OperationResponse.NO_USER_INCORRECT_PASSWORD,
                OperationResponse.ALREADY_LOGGED,
            },
        )

    def _authenticate(
        self,
        login: str | None,
        password: str | None,
        request: Callable[[str, str], OperationResponse],
        duplicate_code: int,
        remote_errors: set[int],
    ) -> Account | None:
        encoded = self.get_encoded_password(password)
        if not login or encoded is None:
            self.register_exception(
                OperationException(OperationResponse.NULL_ARGUMENT_EXCEPTION)
            )
            return None

        with self.accounts_lock:
            active = self.active_accounts.get(login)
            if active is not None:
                self._record_duplicate(active, duplicate_code)
                return None

            response = request(login, encoded)
            session = response.body
            if response.code == OperationResponse.SUCCEED and type(session) is int:
                account = Account(login)
                account.active_session = session
                account.init_data_storage(self.server_accounts_data)
                self.active_accounts[login] = account
                return account
            self._record_remote_error(response, remote_errors)
        return None

    def _record_duplicate(self, account: Account, code: int) -> None:
        if code == OperationResponse.ALREADY_LOGGED:
            response = OperationResponse(code, account.get_active_session())
        else:
            response = OperationResponse.ALREADY_INITIATED_RESPONSE
        self.register_exception(OperationException(response))

    def logout(self, account: Account | None) -> bool:
        if account is None or not account.get_login():
            self.register_exception(
                OperationException(OperationResponse.NULL_ARGUMENT_EXCEPTION)
            )
            return False

        login = account.get_login()
        with self.accounts_lock:
            active = self.active_accounts.get(login)
            session = account.get_active_session()
            if active is not account or session is None:
                self.register_exception(
                    OperationException(OperationResponse.NOT_LOGGED_RESPONSE)
                )
                return False

            response = self.server_auth_data.logout(login, session)
            if response.code == OperationResponse.SUCCEED:
                account.active_session = None
                del self.active_accounts[login]
                return True

            self._record_remote_error(
                response,
                {OperationResponse.NOT_LOGGED, OperationResponse.INCORRECT_SESSION},
            )
        return False

    def _record_remote_error(
        self, response: OperationResponse, accepted_codes: set[int]
    ) -> None:
        accepted_codes = accepted_codes | {
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
            OperationResponse.INCORRECT_RESPONSE,
        }
        if response.code not in accepted_codes:
            response = OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)
        self.register_exception(OperationException(response))

    def register_exception(self, exception: OperationException) -> None:
        with self.exceptions_lock:
            self.exceptions_list.append(exception)

    def get_exceptions(self) -> list[OperationException]:
        with self.exceptions_lock:
            return list(self.exceptions_list)
