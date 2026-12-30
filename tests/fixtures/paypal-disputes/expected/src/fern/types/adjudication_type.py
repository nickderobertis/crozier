

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AdjudicationType(enum.StrEnum):
    """
    The type of adjudication.
    """

    DENY_BUYER = "DENY_BUYER"
    PAYOUT_TO_BUYER = "PAYOUT_TO_BUYER"
    PAYOUT_TO_SELLER = "PAYOUT_TO_SELLER"
    RECOVER_FROM_SELLER = "RECOVER_FROM_SELLER"

    def visit(
        self,
        deny_buyer: typing.Callable[[], T_Result],
        payout_to_buyer: typing.Callable[[], T_Result],
        payout_to_seller: typing.Callable[[], T_Result],
        recover_from_seller: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AdjudicationType.DENY_BUYER:
            return deny_buyer()
        if self is AdjudicationType.PAYOUT_TO_BUYER:
            return payout_to_buyer()
        if self is AdjudicationType.PAYOUT_TO_SELLER:
            return payout_to_seller()
        if self is AdjudicationType.RECOVER_FROM_SELLER:
            return recover_from_seller()
