

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GetAttemptMetricsRequestFiltersStatusOneItem(enum.StrEnum):
    SUCCESS = "success"
    FAILED = "failed"

    def visit(self, success: typing.Callable[[], T_Result], failed: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetAttemptMetricsRequestFiltersStatusOneItem.SUCCESS:
            return success()
        if self is GetAttemptMetricsRequestFiltersStatusOneItem.FAILED:
            return failed()
