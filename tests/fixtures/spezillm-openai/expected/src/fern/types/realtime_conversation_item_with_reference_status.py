

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeConversationItemWithReferenceStatus(enum.StrEnum):
    """
    The status of the item (`completed`, `incomplete`). These have no effect
    on the conversation, but are accepted for consistency with the
    `conversation.item.created` event.
    """

    COMPLETED = "completed"
    INCOMPLETE = "incomplete"

    def visit(self, completed: typing.Callable[[], T_Result], incomplete: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeConversationItemWithReferenceStatus.COMPLETED:
            return completed()
        if self is RealtimeConversationItemWithReferenceStatus.INCOMPLETE:
            return incomplete()
