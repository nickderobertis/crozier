

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeClientEventConversationItemTruncateType(enum.StrEnum):
    """
    The event type, must be `conversation.item.truncate`.
    """

    CONVERSATION_ITEM_TRUNCATE = "conversation.item.truncate"

    def visit(self, conversation_item_truncate: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeClientEventConversationItemTruncateType.CONVERSATION_ITEM_TRUNCATE:
            return conversation_item_truncate()
