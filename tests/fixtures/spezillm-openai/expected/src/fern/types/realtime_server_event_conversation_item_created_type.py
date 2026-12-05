

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventConversationItemCreatedType(enum.StrEnum):
    """
    The event type, must be `conversation.item.created`.
    """

    CONVERSATION_ITEM_CREATED = "conversation.item.created"

    def visit(self, conversation_item_created: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventConversationItemCreatedType.CONVERSATION_ITEM_CREATED:
            return conversation_item_created()
