

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DisputeOutcomeOutcomeCode(enum.StrEnum):
    """
    The outcome of a resolved dispute.
    """

    RESOLVED_BUYER_FAVOUR = "RESOLVED_BUYER_FAVOUR"
    RESOLVED_SELLER_FAVOUR = "RESOLVED_SELLER_FAVOUR"
    RESOLVED_WITH_PAYOUT = "RESOLVED_WITH_PAYOUT"
    CANCELED_BY_BUYER = "CANCELED_BY_BUYER"
    ACCEPTED = "ACCEPTED"
    DENIED = "DENIED"
    NONE = "NONE"

    def visit(
        self,
        resolved_buyer_favour: typing.Callable[[], T_Result],
        resolved_seller_favour: typing.Callable[[], T_Result],
        resolved_with_payout: typing.Callable[[], T_Result],
        canceled_by_buyer: typing.Callable[[], T_Result],
        accepted: typing.Callable[[], T_Result],
        denied: typing.Callable[[], T_Result],
        none: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DisputeOutcomeOutcomeCode.RESOLVED_BUYER_FAVOUR:
            return resolved_buyer_favour()
        if self is DisputeOutcomeOutcomeCode.RESOLVED_SELLER_FAVOUR:
            return resolved_seller_favour()
        if self is DisputeOutcomeOutcomeCode.RESOLVED_WITH_PAYOUT:
            return resolved_with_payout()
        if self is DisputeOutcomeOutcomeCode.CANCELED_BY_BUYER:
            return canceled_by_buyer()
        if self is DisputeOutcomeOutcomeCode.ACCEPTED:
            return accepted()
        if self is DisputeOutcomeOutcomeCode.DENIED:
            return denied()
        if self is DisputeOutcomeOutcomeCode.NONE:
            return none()
