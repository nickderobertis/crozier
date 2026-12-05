

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChatCompletionRequestMessageContentPartTextType(enum.StrEnum):
    """
    The type of the content part.
    """

    TEXT = "text"

    def visit(self, text: typing.Callable[[], T_Result]) -> T_Result:
        if self is ChatCompletionRequestMessageContentPartTextType.TEXT:
            return text()
