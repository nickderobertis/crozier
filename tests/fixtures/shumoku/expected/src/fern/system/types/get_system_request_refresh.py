

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetSystemRequestRefresh(enum.StrEnum):
    """
    Refresh cached release information when true
    """

    TRUE = "true"
    FALSE = "false"

    def visit(self, true: typing.Callable[[], T_Result], false: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetSystemRequestRefresh.TRUE:
            return true()
        if self is GetSystemRequestRefresh.FALSE:
            return false()
