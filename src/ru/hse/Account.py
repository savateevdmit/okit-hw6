from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.OperationResponse import OperationResponse


class Account:
    _SESSION_ERRORS = {
        response.code: response
        for response in (
            OperationResponse.CONNECTION_ERROR_RESPONSE,
            OperationResponse.NOT_LOGGED_RESPONSE,
            OperationResponse.INCORRECT_SESSION_RESPONSE,
        )
    }

    def __init__(self, login: str):
        self.storage: IAccountDataSource | None = None
        self.login = login
        self.active_session: int | None = None

    def get_login(self) -> str:
        return self.login

    def get_active_session(self) -> int | None:
        return self.active_session

    def withdraw(self, amount: float) -> OperationResponse:
        storage, session = self.storage, self.active_session
        if storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE
        return self._check_response(
            storage.withdraw(self.login, session, amount),
            {OperationResponse.SUCCEED, OperationResponse.NO_MONEY},
        )

    def deposit(self, amount: float) -> OperationResponse:
        storage, session = self.storage, self.active_session
        if storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE
        return self._check_response(
            storage.deposit(self.login, session, amount), {OperationResponse.SUCCEED}
        )

    def get_balance(self) -> OperationResponse:
        storage, session = self.storage, self.active_session
        if storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE
        return self._check_response(
            storage.get_balance(self.login, session), {OperationResponse.SUCCEED}
        )

    @staticmethod
    def _check_response(
        response: OperationResponse, amount_codes: set[int]
    ) -> OperationResponse:
        if response.code in Account._SESSION_ERRORS:
            return Account._SESSION_ERRORS[response.code]
        if response.code == OperationResponse.UNDEFINED_ERROR:
            return response
        if response.code in amount_codes and isinstance(response.body, float):
            return response
        return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)

    def init_data_storage(self, accounts_data: IAccountDataSource) -> None:
        self.storage = accounts_data
