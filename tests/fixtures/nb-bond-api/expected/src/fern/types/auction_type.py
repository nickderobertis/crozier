

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuctionType(enum.StrEnum):
    """
    Auction pricing model
    """

    RATE = "RATE"
    PRICE = "PRICE"
    BUYBACK = "BUYBACK"

    def visit(
        self,
        rate: typing.Callable[[], T_Result],
        price: typing.Callable[[], T_Result],
        buyback: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AuctionType.RATE:
            return rate()
        if self is AuctionType.PRICE:
            return price()
        if self is AuctionType.BUYBACK:
            return buyback()
