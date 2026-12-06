

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventConversationItemDeletedType(enum.StrEnum):
    """
    The event type, must be `conversation.item.deleted`.
    """

    CONVERSATION_ITEM_DELETED = "conversation.item.deleted"

    def visit(self, conversation_item_deleted: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventConversationItemDeletedType.CONVERSATION_ITEM_DELETED:
            return conversation_item_deleted()
