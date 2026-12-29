

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SyncEventSessionUpdatedDataInfoPromptSystemMode(enum.StrEnum):
    APPEND = "append"
    REPLACE_AGENT = "replace-agent"

    def visit(self, append: typing.Callable[[], T_Result], replace_agent: typing.Callable[[], T_Result]) -> T_Result:
        if self is SyncEventSessionUpdatedDataInfoPromptSystemMode.APPEND:
            return append()
        if self is SyncEventSessionUpdatedDataInfoPromptSystemMode.REPLACE_AGENT:
            return replace_agent()
