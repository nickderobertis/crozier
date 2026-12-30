

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OfferHistoryEventType(enum.StrEnum):
    """
    The type of the history event.
    """

    PROPOSED = "PROPOSED"
    ACCEPTED = "ACCEPTED"
    DENIED = "DENIED"

    def visit(
        self,
        proposed: typing.Callable[[], T_Result],
        accepted: typing.Callable[[], T_Result],
        denied: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OfferHistoryEventType.PROPOSED:
            return proposed()
        if self is OfferHistoryEventType.ACCEPTED:
            return accepted()
        if self is OfferHistoryEventType.DENIED:
            return denied()
