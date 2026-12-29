

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeProductDepositRatesRateDetailsItemCalculationFrequency(enum.StrEnum):
    """
    The frequency the interest or profit is calculated.
    """

    MONTHLY = "Monthly"
    DAILY = "Daily"
    QUARTERLY = "Quarterly"
    HALF_YEARLY = "HalfYearly"
    ANNUALLY = "Annually"
    NOT_APPLICABLE = "NotApplicable"

    def visit(
        self,
        monthly: typing.Callable[[], T_Result],
        daily: typing.Callable[[], T_Result],
        quarterly: typing.Callable[[], T_Result],
        half_yearly: typing.Callable[[], T_Result],
        annually: typing.Callable[[], T_Result],
        not_applicable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeProductDepositRatesRateDetailsItemCalculationFrequency.MONTHLY:
            return monthly()
        if self is AeProductDepositRatesRateDetailsItemCalculationFrequency.DAILY:
            return daily()
        if self is AeProductDepositRatesRateDetailsItemCalculationFrequency.QUARTERLY:
            return quarterly()
        if self is AeProductDepositRatesRateDetailsItemCalculationFrequency.HALF_YEARLY:
            return half_yearly()
        if self is AeProductDepositRatesRateDetailsItemCalculationFrequency.ANNUALLY:
            return annually()
        if self is AeProductDepositRatesRateDetailsItemCalculationFrequency.NOT_APPLICABLE:
            return not_applicable()
