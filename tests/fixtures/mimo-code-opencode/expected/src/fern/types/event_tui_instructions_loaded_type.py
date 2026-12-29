

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventTuiInstructionsLoadedType(enum.StrEnum):
    TUI_INSTRUCTIONS_LOADED = "tui.instructions.loaded"

    def visit(self, tui_instructions_loaded: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventTuiInstructionsLoadedType.TUI_INSTRUCTIONS_LOADED:
            return tui_instructions_loaded()
