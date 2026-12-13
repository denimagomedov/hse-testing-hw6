import base64

from javaobj import JavaClass, JavaObject, dumps, loads
from javaobj.constants import ClassDescFlags


def _java_class(
    name: str, version: int, field: str = "", parent: JavaClass | None = None
) -> JavaClass:
    descriptor = JavaClass()
    descriptor.name = f"java.lang.{name}"
    descriptor.serialVersionUID = version
    descriptor.flags = ClassDescFlags.SC_SERIALIZABLE
    if field:
        descriptor.fields_names = ["value"]
        descriptor.fields_types = [field]
    descriptor.superclass = parent
    return descriptor


_NUMBER = _java_class("Number", -8742448824652078965)
_JAVA_SCALARS: dict[type[object], JavaClass] = {
    bool: _java_class("Boolean", -3665804199014368530, "Z"),
    int: _java_class("Long", 4290774380558885855, "J", _NUMBER),
    float: _java_class("Double", -9172774392245257468, "D", _NUMBER),
}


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

    NOT_LOGGED_RESPONSE: "OperationResponse"
    INCORRECT_SESSION_RESPONSE: "OperationResponse"
    CONNECTION_ERROR_RESPONSE: "OperationResponse"

    def __init__(self, code: int, body: object = None) -> None:
        self.code = code
        self.body = body

    def to_result_string(self) -> str:
        if self.body is None:
            return str(self.code)
        if isinstance(self.body, OperationResponse):
            return f"{self.code}|3|{self.body.to_result_string()}"
        if isinstance(self.body, str):
            return f"{self.code}|1|{self.body}"
        return f"{self.code}|2|{self._response_to_string(self.body)}"

    @classmethod
    def from_string(cls, string: str) -> "OperationResponse":
        try:
            code_text, separator, payload = string.partition("|")
            code = int(code_text)
            if separator:
                return cls(code, cls._parse_body(payload))
            if code < 0:
                raise ValueError("Negative response code")
            return cls(code)
        except (ValueError, RuntimeError):
            return cls(cls.UNDEFINED_ERROR, string)

    @classmethod
    def _parse_body(cls, payload: str) -> object:
        mode, separator, body = payload.partition("|")
        if separator:
            match int(mode):
                case 1:
                    return body
                case 2:
                    return cls._response_from_string(body)
                case 3:
                    return cls.from_string(body)
        raise ValueError(f"Unknown response mode: {mode}")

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
    def _response_to_string(obj: object) -> str:
        descriptor = _JAVA_SCALARS.get(type(obj))
        if descriptor is None:
            raise RuntimeError(f"Unsupported response body: {type(obj).__name__}")
        value = JavaObject()
        value.classdesc = descriptor
        setattr(value, "value", obj)
        try:
            return base64.b64encode(dumps(value)).decode("ascii")
        except Exception as error:
            raise RuntimeError(f"Serialization error: {error}") from error

    @staticmethod
    def _response_from_string(string: str) -> object:
        try:
            value = loads(base64.b64decode(string, validate=True)).value
        except Exception as error:
            raise RuntimeError(f"Deserialization error: {error}") from error
        if not isinstance(value, (bool, int, float)):
            raise ValueError("Unsupported Java response body")
        return value


OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(OperationResponse.NOT_LOGGED)
OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(
    OperationResponse.INCORRECT_SESSION
)
OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(
    OperationResponse.CONNECTION_ERROR
)
