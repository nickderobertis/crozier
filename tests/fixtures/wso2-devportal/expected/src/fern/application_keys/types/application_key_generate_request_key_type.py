

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ApplicationKeyGenerateRequestKeyType(enum.StrEnum):
    PRODUCTION = "PRODUCTION"
    SANDBOX = "SANDBOX"

    def visit(self, production: typing.Callable[[], T_Result], sandbox: typing.Callable[[], T_Result]) -> T_Result:
        if self is ApplicationKeyGenerateRequestKeyType.PRODUCTION:
            return production()
        if self is ApplicationKeyGenerateRequestKeyType.SANDBOX:
            return sandbox()
