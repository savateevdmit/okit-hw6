from ru.hse.OperationResponse import OperationResponse


class OperationException(Exception):
    def __init__(self, response: OperationResponse):
        super().__init__(response)
        self.response = response

    def to_result_string(self) -> str:
        return self.response.to_result_string()

    def __str__(self) -> str:
        return str(self.response)
