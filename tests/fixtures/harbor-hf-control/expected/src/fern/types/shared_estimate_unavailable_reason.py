

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SharedEstimateUnavailableReason(enum.StrEnum):
    CORRECTION_HISTORY_UNAVAILABLE = "correction_history_unavailable"
    PRICING_UNSET = "pricing_unset"
    USAGE_UNAVAILABLE = "usage_unavailable"

    def visit(
        self,
        correction_history_unavailable: typing.Callable[[], T_Result],
        pricing_unset: typing.Callable[[], T_Result],
        usage_unavailable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SharedEstimateUnavailableReason.CORRECTION_HISTORY_UNAVAILABLE:
            return correction_history_unavailable()
        if self is SharedEstimateUnavailableReason.PRICING_UNSET:
            return pricing_unset()
        if self is SharedEstimateUnavailableReason.USAGE_UNAVAILABLE:
            return usage_unavailable()
