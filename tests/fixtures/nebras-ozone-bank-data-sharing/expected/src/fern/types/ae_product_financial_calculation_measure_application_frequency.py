

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeProductFinancialCalculationMeasureApplicationFrequency(enum.StrEnum):
    """
    Frequency at which reward, interest, or profit is applied, such as monthly or quarterly,  including Islamic profit distribution
    """

    MONTHLY = "Monthly"
    DAILY = "Daily"

    def visit(self, monthly: typing.Callable[[], T_Result], daily: typing.Callable[[], T_Result]) -> T_Result:
        if self is AeProductFinancialCalculationMeasureApplicationFrequency.MONTHLY:
            return monthly()
        if self is AeProductFinancialCalculationMeasureApplicationFrequency.DAILY:
            return daily()
