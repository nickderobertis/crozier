

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventTuiToastShowType(enum.StrEnum):
    TUI_TOAST_SHOW = "tui.toast.show"

    def visit(self, tui_toast_show: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventTuiToastShowType.TUI_TOAST_SHOW:
            return tui_toast_show()
