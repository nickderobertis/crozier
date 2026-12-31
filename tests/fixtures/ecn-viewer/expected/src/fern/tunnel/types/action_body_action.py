

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ActionBodyAction(enum.StrEnum):
    OPEN = "open"
    CLOSE = "close"

    def visit(self, open: typing.Callable[[], T_Result], close: typing.Callable[[], T_Result]) -> T_Result:
        if self is ActionBodyAction.OPEN:
            return open()
        if self is ActionBodyAction.CLOSE:
            return close()
