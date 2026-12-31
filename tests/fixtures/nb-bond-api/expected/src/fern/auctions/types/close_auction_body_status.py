

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CloseAuctionBodyStatus(enum.StrEnum):
    """
    Target status. Only "closed" is accepted today; enum extensible later.
    """

    CLOSED = "closed"

    def visit(self, closed: typing.Callable[[], T_Result]) -> T_Result:
        if self is CloseAuctionBodyStatus.CLOSED:
            return closed()
