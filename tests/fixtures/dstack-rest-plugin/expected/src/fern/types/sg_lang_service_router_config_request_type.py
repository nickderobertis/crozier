

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SgLangServiceRouterConfigRequestType(enum.StrEnum):
    """
    The router type
    """

    SGLANG = "sglang"

    def visit(self, sglang: typing.Callable[[], T_Result]) -> T_Result:
        if self is SgLangServiceRouterConfigRequestType.SGLANG:
            return sglang()
