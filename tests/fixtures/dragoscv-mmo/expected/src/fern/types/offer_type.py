

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OfferType(enum.StrEnum):
    SUBSCRIPTION = "subscription"
    RENT = "rent"
    BUY = "buy"
    FREE = "free"
    ADS = "ads"

    def visit(
        self,
        subscription: typing.Callable[[], T_Result],
        rent: typing.Callable[[], T_Result],
        buy: typing.Callable[[], T_Result],
        free: typing.Callable[[], T_Result],
        ads: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OfferType.SUBSCRIPTION:
            return subscription()
        if self is OfferType.RENT:
            return rent()
        if self is OfferType.BUY:
            return buy()
        if self is OfferType.FREE:
            return free()
        if self is OfferType.ADS:
            return ads()
