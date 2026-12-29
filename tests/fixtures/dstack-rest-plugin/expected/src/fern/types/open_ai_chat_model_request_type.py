

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OpenAiChatModelRequestType(enum.StrEnum):
    """
    The type of the model
    """

    CHAT = "chat"

    def visit(self, chat: typing.Callable[[], T_Result]) -> T_Result:
        if self is OpenAiChatModelRequestType.CHAT:
            return chat()
