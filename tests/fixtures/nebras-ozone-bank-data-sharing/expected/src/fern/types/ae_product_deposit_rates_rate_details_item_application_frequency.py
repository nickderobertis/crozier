

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeProductDepositRatesRateDetailsItemApplicationFrequency(enum.StrEnum):
    """
    When the interest or profit is applied to the account.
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
        if self is AeProductDepositRatesRateDetailsItemApplicationFrequency.MONTHLY:
            return monthly()
        if self is AeProductDepositRatesRateDetailsItemApplicationFrequency.DAILY:
            return daily()
        if self is AeProductDepositRatesRateDetailsItemApplicationFrequency.QUARTERLY:
            return quarterly()
        if self is AeProductDepositRatesRateDetailsItemApplicationFrequency.HALF_YEARLY:
            return half_yearly()
        if self is AeProductDepositRatesRateDetailsItemApplicationFrequency.ANNUALLY:
            return annually()
        if self is AeProductDepositRatesRateDetailsItemApplicationFrequency.NOT_APPLICABLE:
            return not_applicable()
