

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventTuiCommandExecuteType(enum.StrEnum):
    TUI_COMMAND_EXECUTE = "tui.command.execute"

    def visit(self, tui_command_execute: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventTuiCommandExecuteType.TUI_COMMAND_EXECUTE:
            return tui_command_execute()
