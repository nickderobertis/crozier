

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ClickEventEvent(enum.StrEnum):
    CLICK = "click"

    def visit(self, click: typing.Callable[[], T_Result]) -> T_Result:
        if self is ClickEventEvent.CLICK:
            return click()
