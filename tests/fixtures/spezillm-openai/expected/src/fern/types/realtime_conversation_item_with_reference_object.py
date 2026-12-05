

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeConversationItemWithReferenceObject(enum.StrEnum):
    """
    Identifier for the API object being returned - always `realtime.item`.
    """

    REALTIME_ITEM = "realtime.item"

    def visit(self, realtime_item: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeConversationItemWithReferenceObject.REALTIME_ITEM:
            return realtime_item()
