

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuctionStatus(enum.StrEnum):
    """
    Auction lifecycle status
    """

    OPEN = "open"
    CLOSED = "closed"
    FINALISED = "finalised"
    CANCELLED = "cancelled"

    def visit(
        self,
        open: typing.Callable[[], T_Result],
        closed: typing.Callable[[], T_Result],
        finalised: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AuctionStatus.OPEN:
            return open()
        if self is AuctionStatus.CLOSED:
            return closed()
        if self is AuctionStatus.FINALISED:
            return finalised()
        if self is AuctionStatus.CANCELLED:
            return cancelled()
