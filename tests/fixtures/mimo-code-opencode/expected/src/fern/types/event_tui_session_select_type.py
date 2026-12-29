

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventTuiSessionSelectType(enum.StrEnum):
    TUI_SESSION_SELECT = "tui.session.select"

    def visit(self, tui_session_select: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventTuiSessionSelectType.TUI_SESSION_SELECT:
            return tui_session_select()
