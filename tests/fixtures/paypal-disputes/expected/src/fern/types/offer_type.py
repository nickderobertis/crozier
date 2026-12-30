

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OfferType(enum.StrEnum):
    """
    The merchant-proposed offer type for the dispute.
    """

    REFUND = "REFUND"
    REFUND_WITH_RETURN = "REFUND_WITH_RETURN"
    REFUND_WITH_REPLACEMENT = "REFUND_WITH_REPLACEMENT"
    REPLACEMENT_WITHOUT_REFUND = "REPLACEMENT_WITHOUT_REFUND"

    def visit(
        self,
        refund: typing.Callable[[], T_Result],
        refund_with_return: typing.Callable[[], T_Result],
        refund_with_replacement: typing.Callable[[], T_Result],
        replacement_without_refund: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OfferType.REFUND:
            return refund()
        if self is OfferType.REFUND_WITH_RETURN:
            return refund_with_return()
        if self is OfferType.REFUND_WITH_REPLACEMENT:
            return refund_with_replacement()
        if self is OfferType.REPLACEMENT_WITHOUT_REFUND:
            return replacement_without_refund()
