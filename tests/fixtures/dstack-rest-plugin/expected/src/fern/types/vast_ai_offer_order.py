

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VastAiOfferOrder(enum.StrEnum):
    """
    An enumeration.
    """

    SCORE = "score"
    PRICE = "price"

    def visit(self, score: typing.Callable[[], T_Result], price: typing.Callable[[], T_Result]) -> T_Result:
        if self is VastAiOfferOrder.SCORE:
            return score()
        if self is VastAiOfferOrder.PRICE:
            return price()
