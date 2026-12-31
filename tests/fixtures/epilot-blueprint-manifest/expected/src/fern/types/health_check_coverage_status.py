

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HealthCheckCoverageStatus(enum.StrEnum):
    COMPLETED = "completed"
    PARTIAL = "partial"
    SKIPPED = "skipped"
    NOT_APPLICABLE = "not_applicable"

    def visit(
        self,
        completed: typing.Callable[[], T_Result],
        partial: typing.Callable[[], T_Result],
        skipped: typing.Callable[[], T_Result],
        not_applicable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HealthCheckCoverageStatus.COMPLETED:
            return completed()
        if self is HealthCheckCoverageStatus.PARTIAL:
            return partial()
        if self is HealthCheckCoverageStatus.SKIPPED:
            return skipped()
        if self is HealthCheckCoverageStatus.NOT_APPLICABLE:
            return not_applicable()
