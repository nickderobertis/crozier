

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SessionCommandRequestSystemMode(enum.StrEnum):
    """
    Whether the selected system prompt appends to or replaces the agent prompt. Later values are ignored.
    """

    APPEND = "append"
    REPLACE_AGENT = "replace-agent"

    def visit(self, append: typing.Callable[[], T_Result], replace_agent: typing.Callable[[], T_Result]) -> T_Result:
        if self is SessionCommandRequestSystemMode.APPEND:
            return append()
        if self is SessionCommandRequestSystemMode.REPLACE_AGENT:
            return replace_agent()
