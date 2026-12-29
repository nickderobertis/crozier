

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SupportingInfoSource(enum.StrEnum):
    """
    The source of the Information.
    """

    SUBMITTED_BY_BUYER = "SUBMITTED_BY_BUYER"
    SUBMITTED_BY_SELLER = "SUBMITTED_BY_SELLER"
    SUBMITTED_BY_PARTNER = "SUBMITTED_BY_PARTNER"

    def visit(
        self,
        submitted_by_buyer: typing.Callable[[], T_Result],
        submitted_by_seller: typing.Callable[[], T_Result],
        submitted_by_partner: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SupportingInfoSource.SUBMITTED_BY_BUYER:
            return submitted_by_buyer()
        if self is SupportingInfoSource.SUBMITTED_BY_SELLER:
            return submitted_by_seller()
        if self is SupportingInfoSource.SUBMITTED_BY_PARTNER:
            return submitted_by_partner()
