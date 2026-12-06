

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeClientEventConversationItemCreateType(enum.StrEnum):
    """
    The event type, must be `conversation.item.create`.
    """

    CONVERSATION_ITEM_CREATE = "conversation.item.create"

    def visit(self, conversation_item_create: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeClientEventConversationItemCreateType.CONVERSATION_ITEM_CREATE:
            return conversation_item_create()
