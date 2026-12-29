

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeProductRateFrequencyCodes(enum.StrEnum):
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
        if self is AeProductRateFrequencyCodes.MONTHLY:
            return monthly()
        if self is AeProductRateFrequencyCodes.DAILY:
            return daily()
        if self is AeProductRateFrequencyCodes.QUARTERLY:
            return quarterly()
        if self is AeProductRateFrequencyCodes.ANNUALLY:
            return annually()
