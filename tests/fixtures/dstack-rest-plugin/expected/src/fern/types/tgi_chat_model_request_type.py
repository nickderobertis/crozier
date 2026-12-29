

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TgiChatModelRequestType(enum.StrEnum):
    """
    The type of the model
    """

    CHAT = "chat"

    def visit(self, chat: typing.Callable[[], T_Result]) -> T_Result:
        if self is TgiChatModelRequestType.CHAT:
            return chat()
