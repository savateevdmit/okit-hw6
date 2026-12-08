import base64
from typing import ClassVar

import javaobj


class OperationResponse:
    SUCCEED = 0
    ALREADY_LOGGED = 1
    NOT_LOGGED = 2
    NO_USER_INCORRECT_PASSWORD = 3
    INCORRECT_RESPONSE = 4
    UNDEFINED_ERROR = 5
    INCORRECT_SESSION = 6
    NO_MONEY = 7
    ENCODING_ERROR = 8
    ALREADY_INITIATED = 9
    NULL_ARGUMENT = 10
    CONNECTION_ERROR = 11

    ACCOUNT_MANAGER_RESPONSE: ClassVar["OperationResponse"]
    NO_USER_INCORRECT_PASSWORD_RESPONSE: ClassVar["OperationResponse"]
    UNDEFINED_ERROR_RESPONSE: ClassVar["OperationResponse"]
    NOT_LOGGED_RESPONSE: ClassVar["OperationResponse"]
    INCORRECT_SESSION_RESPONSE: ClassVar["OperationResponse"]
    SUCCEED_RESPONSE: ClassVar["OperationResponse"]
    NO_MONEY_RESPONSE: ClassVar["OperationResponse"]
    ENCODING_ERROR_RESPONSE: ClassVar["OperationResponse"]
    ALREADY_INITIATED_RESPONSE: ClassVar["OperationResponse"]
    NULL_ARGUMENT_EXCEPTION: ClassVar["OperationResponse"]
    CONNECTION_ERROR_RESPONSE: ClassVar["OperationResponse"]

    def __init__(self, code: int, body: object = None):
        self.code = code
        self.body = body

    def to_result_string(self) -> str:
        body = self.body
        if body is None:
            return str(self.code)
        if isinstance(body, OperationResponse):
            return f"{self.code}|3|{body.to_result_string()}"
        if isinstance(body, str):
            return f"{self.code}|1|{body}"
        return f"{self.code}|2|{self._response_to_string(body)}"

    @classmethod
    def from_string(cls, string: str) -> "OperationResponse":
        code_text, separator, payload = string.partition("|")
        try:
            code = int(code_text)
            if code < 0:
                raise ValueError("Negative response code")
            return cls._parse_body(code, payload) if separator else cls(code)
        except (ValueError, RecursionError):
            return cls(cls.UNDEFINED_ERROR, string)

    @classmethod
    def _parse_body(cls, code: int, payload: str) -> "OperationResponse":
        mode, separator, body = payload.partition("|")
        if separator:
            if mode == "1":
                return cls(code, body)
            if mode == "2":
                return cls(code, cls._response_from_string(body))
            if mode == "3":
                return cls(code, cls.from_string(body))
        raise ValueError("Unknown or incomplete response format")

    @classmethod
    def code_to_error_message(cls, code: int) -> str:
        messages = {
            cls.SUCCEED: "SUCCEED",
            cls.ALREADY_LOGGED: "ALREADY LOGGED OR REGISTERED",
            cls.NOT_LOGGED: "NOT LOGGED",
            cls.NO_USER_INCORRECT_PASSWORD: "INCORRECT PASSWORD OR NO SUCH USER",
            cls.INCORRECT_RESPONSE: "INCORRECT RESPONCE",
            cls.UNDEFINED_ERROR: "UNDEFINED ERROR",
            cls.INCORRECT_SESSION: "INCORRECT SESSION NUMBER",
            cls.NO_MONEY: "NOT ENOUGH MONEYS ON BALANCE",
            cls.ENCODING_ERROR: "ENCODING CANNOT BE MADE",
            cls.ALREADY_INITIATED: "ACCOUNT WAS ALREADY INITIATED",
            cls.NULL_ARGUMENT: "Null argument is prohibited",
            cls.CONNECTION_ERROR: "No connection to server",
        }
        return messages.get(code, f"CODE_{code}")

    def __str__(self) -> str:
        message = self.code_to_error_message(self.code)
        if self.body is not None:
            return f"{message}[{self.body}]"
        return message

    @staticmethod
    def _response_to_string(body: object) -> str:
        # ObjectOutputStream descriptors for numbers in the server protocol.
        if type(body) is int:
            name, serial_id, field = "Long", 4290774380558885855, "J"
        elif type(body) is float:
            name, serial_id, field = "Double", -9172774392245257468, "D"
        else:
            raise TypeError("Expected a Java Long or Double response body")

        number = javaobj.JavaClass()
        number.name = "java.lang.Number"
        number.serialVersionUID = -8742448824652078965
        number.flags = 2  # SC_SERIALIZABLE

        descriptor = javaobj.JavaClass()
        descriptor.name = f"java.lang.{name}"
        descriptor.serialVersionUID = serial_id
        descriptor.flags = number.flags
        descriptor.fields_names = ["value"]
        descriptor.fields_types = [field]
        descriptor.superclass = number

        boxed = javaobj.JavaObject()
        boxed.classdesc = descriptor
        setattr(boxed, "value", body)
        return base64.b64encode(javaobj.dumps(boxed)).decode("ascii")

    @staticmethod
    def _response_from_string(string: str) -> int | float:
        try:
            value = javaobj.loads(base64.b64decode(string, validate=True))
            name = value.get_class().name
            if name in {"java.lang.Integer", "java.lang.Long"}:
                return int(value.value)
            if name == "java.lang.Double":
                return float(value.value)
        except Exception as error:
            raise ValueError("Invalid Java response body") from error
        raise ValueError("Unsupported Java response body")


OperationResponse.ACCOUNT_MANAGER_RESPONSE = OperationResponse(
    OperationResponse.ALREADY_LOGGED
)
OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE = OperationResponse(
    OperationResponse.NO_USER_INCORRECT_PASSWORD
)
OperationResponse.UNDEFINED_ERROR_RESPONSE = OperationResponse(
    OperationResponse.UNDEFINED_ERROR
)
OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(OperationResponse.NOT_LOGGED)
OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(
    OperationResponse.INCORRECT_SESSION
)
OperationResponse.SUCCEED_RESPONSE = OperationResponse(OperationResponse.SUCCEED)
OperationResponse.NO_MONEY_RESPONSE = OperationResponse(OperationResponse.NO_MONEY)
OperationResponse.ENCODING_ERROR_RESPONSE = OperationResponse(
    OperationResponse.ENCODING_ERROR
)
OperationResponse.ALREADY_INITIATED_RESPONSE = OperationResponse(
    OperationResponse.ALREADY_INITIATED
)
OperationResponse.NULL_ARGUMENT_EXCEPTION = OperationResponse(
    OperationResponse.NULL_ARGUMENT
)
OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(
    OperationResponse.CONNECTION_ERROR
)
