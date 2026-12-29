

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AcceptClaimType(enum.StrEnum):
    """
    The refund type proposed by the merchant for the dispute.
    """

    REFUND = "REFUND"
    REFUND_WITH_RETURN = "REFUND_WITH_RETURN"
    PARTIAL_REFUND = "PARTIAL_REFUND"
    REFUND_WITH_RETURN_SHIPMENT_LABEL = "REFUND_WITH_RETURN_SHIPMENT_LABEL"

    def visit(
        self,
        refund: typing.Callable[[], T_Result],
        refund_with_return: typing.Callable[[], T_Result],
        partial_refund: typing.Callable[[], T_Result],
        refund_with_return_shipment_label: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AcceptClaimType.REFUND:
            return refund()
        if self is AcceptClaimType.REFUND_WITH_RETURN:
            return refund_with_return()
        if self is AcceptClaimType.PARTIAL_REFUND:
            return partial_refund()
        if self is AcceptClaimType.REFUND_WITH_RETURN_SHIPMENT_LABEL:
            return refund_with_return_shipment_label()
