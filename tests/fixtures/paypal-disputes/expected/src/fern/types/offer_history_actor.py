

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OfferHistoryActor(enum.StrEnum):
    """
    The event-related actor.
    """

    BUYER = "BUYER"
    SELLER = "SELLER"

    def visit(self, buyer: typing.Callable[[], T_Result], seller: typing.Callable[[], T_Result]) -> T_Result:
        if self is OfferHistoryActor.BUYER:
            return buyer()
        if self is OfferHistoryActor.SELLER:
            return seller()
