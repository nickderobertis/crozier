

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GetAttemptMetricsRequestFiltersStatusZero(enum.StrEnum):
    SUCCESS = "success"
    FAILED = "failed"

    def visit(self, success: typing.Callable[[], T_Result], failed: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetAttemptMetricsRequestFiltersStatusZero.SUCCESS:
            return success()
        if self is GetAttemptMetricsRequestFiltersStatusZero.FAILED:
            return failed()
