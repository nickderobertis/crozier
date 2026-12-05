

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventConversationCreatedType(enum.StrEnum):
    """
    The event type, must be `conversation.created`.
    """

    CONVERSATION_CREATED = "conversation.created"

    def visit(self, conversation_created: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventConversationCreatedType.CONVERSATION_CREATED:
            return conversation_created()
