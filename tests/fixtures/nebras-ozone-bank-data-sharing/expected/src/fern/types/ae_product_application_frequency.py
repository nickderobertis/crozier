

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeProductApplicationFrequency(enum.StrEnum):
    """
    Describes how often the rate is charged, especially in relation to the conditions or triggers (e.g., monthly, one-off, or on each trigger)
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
        if self is AeProductApplicationFrequency.MONTHLY:
            return monthly()
        if self is AeProductApplicationFrequency.DAILY:
            return daily()
        if self is AeProductApplicationFrequency.QUARTERLY:
            return quarterly()
        if self is AeProductApplicationFrequency.ANNUALLY:
            return annually()
