

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventTuiPromptAppendType(enum.StrEnum):
    TUI_PROMPT_APPEND = "tui.prompt.append"

    def visit(self, tui_prompt_append: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventTuiPromptAppendType.TUI_PROMPT_APPEND:
            return tui_prompt_append()
