

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EvidenceSource(enum.StrEnum):
    """
    The source of the evidence.
    """

    REQUESTED_FROM_BUYER = "REQUESTED_FROM_BUYER"
    REQUESTED_FROM_SELLER = "REQUESTED_FROM_SELLER"
    SUBMITTED_BY_BUYER = "SUBMITTED_BY_BUYER"
    SUBMITTED_BY_SELLER = "SUBMITTED_BY_SELLER"
    SUBMITTED_BY_PARTNER = "SUBMITTED_BY_PARTNER"

    def visit(
        self,
        requested_from_buyer: typing.Callable[[], T_Result],
        requested_from_seller: typing.Callable[[], T_Result],
        submitted_by_buyer: typing.Callable[[], T_Result],
        submitted_by_seller: typing.Callable[[], T_Result],
        submitted_by_partner: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EvidenceSource.REQUESTED_FROM_BUYER:
            return requested_from_buyer()
        if self is EvidenceSource.REQUESTED_FROM_SELLER:
            return requested_from_seller()
        if self is EvidenceSource.SUBMITTED_BY_BUYER:
            return submitted_by_buyer()
        if self is EvidenceSource.SUBMITTED_BY_SELLER:
            return submitted_by_seller()
        if self is EvidenceSource.SUBMITTED_BY_PARTNER:
            return submitted_by_partner()
