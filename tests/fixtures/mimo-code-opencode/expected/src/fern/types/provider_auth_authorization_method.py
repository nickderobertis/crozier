

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProviderAuthAuthorizationMethod(enum.StrEnum):
    AUTO = "auto"
    CODE = "code"

    def visit(self, auto: typing.Callable[[], T_Result], code: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProviderAuthAuthorizationMethod.AUTO:
            return auto()
        if self is ProviderAuthAuthorizationMethod.CODE:
            return code()
