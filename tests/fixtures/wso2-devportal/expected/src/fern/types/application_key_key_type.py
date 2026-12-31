

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ApplicationKeyKeyType(enum.StrEnum):
    """
    Describes to which endpoint the key belongs
    """

    PRODUCTION = "PRODUCTION"
    SANDBOX = "SANDBOX"

    def visit(self, production: typing.Callable[[], T_Result], sandbox: typing.Callable[[], T_Result]) -> T_Result:
        if self is ApplicationKeyKeyType.PRODUCTION:
            return production()
        if self is ApplicationKeyKeyType.SANDBOX:
            return sandbox()
