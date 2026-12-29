

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AdjudicateAdjudicationOutcome(enum.StrEnum):
    """
    The outcome of the adjudication.
    """

    BUYER_FAVOR = "BUYER_FAVOR"
    SELLER_FAVOR = "SELLER_FAVOR"

    def visit(
        self, buyer_favor: typing.Callable[[], T_Result], seller_favor: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AdjudicateAdjudicationOutcome.BUYER_FAVOR:
            return buyer_favor()
        if self is AdjudicateAdjudicationOutcome.SELLER_FAVOR:
            return seller_favor()
