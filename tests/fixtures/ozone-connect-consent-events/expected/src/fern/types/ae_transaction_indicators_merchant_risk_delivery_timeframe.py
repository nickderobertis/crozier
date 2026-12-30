

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeTransactionIndicatorsMerchantRiskDeliveryTimeframe(enum.StrEnum):
    """
    Timeframe for the delivery of purchased items
    """

    ELECTRONIC_DELIVERY = "ElectronicDelivery"
    SAME_DAY_SHIPPING = "SameDayShipping"
    OVERNIGHT_SHIPPING = "OvernightShipping"
    MORE_THAN1DAY_SHIPPING = "MoreThan1DayShipping"

    def visit(
        self,
        electronic_delivery: typing.Callable[[], T_Result],
        same_day_shipping: typing.Callable[[], T_Result],
        overnight_shipping: typing.Callable[[], T_Result],
        more_than1day_shipping: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeTransactionIndicatorsMerchantRiskDeliveryTimeframe.ELECTRONIC_DELIVERY:
            return electronic_delivery()
        if self is AeTransactionIndicatorsMerchantRiskDeliveryTimeframe.SAME_DAY_SHIPPING:
            return same_day_shipping()
        if self is AeTransactionIndicatorsMerchantRiskDeliveryTimeframe.OVERNIGHT_SHIPPING:
            return overnight_shipping()
        if self is AeTransactionIndicatorsMerchantRiskDeliveryTimeframe.MORE_THAN1DAY_SHIPPING:
            return more_than1day_shipping()
