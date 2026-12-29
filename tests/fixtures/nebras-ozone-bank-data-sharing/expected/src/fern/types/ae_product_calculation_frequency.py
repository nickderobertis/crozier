

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeProductCalculationFrequency(enum.StrEnum):
    """
    Describes how often the interest rate is calculated
    """

    MONTHLY = "Monthly"
    DAILY = "Daily"
    QUARTERLY = "Quarterly"
    ANNUALLY = "Annually"

    def visit(
        self,
        monthly: typing.Callable[[], T_Result],
        daily: typing.Callable[[], T_Result],
        quarterly: typing.Callable[[], T_Result],
        annually: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeProductCalculationFrequency.MONTHLY:
            return monthly()
        if self is AeProductCalculationFrequency.DAILY:
            return daily()
        if self is AeProductCalculationFrequency.QUARTERLY:
            return quarterly()
        if self is AeProductCalculationFrequency.ANNUALLY:
            return annually()
