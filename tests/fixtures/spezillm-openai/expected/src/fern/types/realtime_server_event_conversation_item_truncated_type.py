

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventConversationItemTruncatedType(enum.StrEnum):
    """
    The event type, must be `conversation.item.truncated`.
    """

    CONVERSATION_ITEM_TRUNCATED = "conversation.item.truncated"

    def visit(self, conversation_item_truncated: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventConversationItemTruncatedType.CONVERSATION_ITEM_TRUNCATED:
            return conversation_item_truncated()
