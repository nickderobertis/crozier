

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GlobalSessionPromptSystemMode(enum.StrEnum):
    APPEND = "append"
    REPLACE_AGENT = "replace-agent"

    def visit(self, append: typing.Callable[[], T_Result], replace_agent: typing.Callable[[], T_Result]) -> T_Result:
        if self is GlobalSessionPromptSystemMode.APPEND:
            return append()
        if self is GlobalSessionPromptSystemMode.REPLACE_AGENT:
            return replace_agent()
