

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChatCompletionRequestToolMessageRole(enum.StrEnum):
    """
    The role of the messages author, in this case `tool`.
    """

    TOOL = "tool"

    def visit(self, tool: typing.Callable[[], T_Result]) -> T_Result:
        if self is ChatCompletionRequestToolMessageRole.TOOL:
            return tool()
