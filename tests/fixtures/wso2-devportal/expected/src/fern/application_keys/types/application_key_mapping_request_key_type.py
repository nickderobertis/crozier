

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ApplicationKeyMappingRequestKeyType(enum.StrEnum):
    PRODUCTION = "PRODUCTION"
    SANDBOX = "SANDBOX"

    def visit(self, production: typing.Callable[[], T_Result], sandbox: typing.Callable[[], T_Result]) -> T_Result:
        if self is ApplicationKeyMappingRequestKeyType.PRODUCTION:
            return production()
        if self is ApplicationKeyMappingRequestKeyType.SANDBOX:
            return sandbox()
