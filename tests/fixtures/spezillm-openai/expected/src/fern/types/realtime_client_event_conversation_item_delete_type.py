

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeClientEventConversationItemDeleteType(enum.StrEnum):
    """
    The event type, must be `conversation.item.delete`.
    """

    CONVERSATION_ITEM_DELETE = "conversation.item.delete"

    def visit(self, conversation_item_delete: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeClientEventConversationItemDeleteType.CONVERSATION_ITEM_DELETE:
            return conversation_item_delete()
