

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeTransactionIndicatorsMerchantRiskPreOrderPurchaseIndicator(enum.StrEnum):
    """
    Indicates if this is a pre-ordered item
    """

    MERCHANDISE_AVAILABLE = "MerchandiseAvailable"
    FUTURE_AVAILABILITY = "FutureAvailability"

    def visit(
        self, merchandise_available: typing.Callable[[], T_Result], future_availability: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AeTransactionIndicatorsMerchantRiskPreOrderPurchaseIndicator.MERCHANDISE_AVAILABLE:
            return merchandise_available()
        if self is AeTransactionIndicatorsMerchantRiskPreOrderPurchaseIndicator.FUTURE_AVAILABILITY:
            return future_availability()
