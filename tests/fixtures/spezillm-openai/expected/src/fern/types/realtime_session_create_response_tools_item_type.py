

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeSessionCreateResponseToolsItemType(enum.StrEnum):
    """
    The type of the tool, i.e. `function`.
    """

    FUNCTION = "function"

    def visit(self, function: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeSessionCreateResponseToolsItemType.FUNCTION:
            return function()
