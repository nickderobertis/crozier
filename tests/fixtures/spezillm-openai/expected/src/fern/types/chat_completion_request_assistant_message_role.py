

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChatCompletionRequestAssistantMessageRole(enum.StrEnum):
    """
    The role of the messages author, in this case `assistant`.
    """

    ASSISTANT = "assistant"

    def visit(self, assistant: typing.Callable[[], T_Result]) -> T_Result:
        if self is ChatCompletionRequestAssistantMessageRole.ASSISTANT:
            return assistant()
