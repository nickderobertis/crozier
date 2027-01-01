

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HealthCheckCoverageScope(enum.StrEnum):
    TRACKED_RESOURCES = "tracked_resources"
    ORG_WIDE = "org_wide"
    SOURCE_COMPARISON = "source_comparison"

    def visit(
        self,
        tracked_resources: typing.Callable[[], T_Result],
        org_wide: typing.Callable[[], T_Result],
        source_comparison: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HealthCheckCoverageScope.TRACKED_RESOURCES:
            return tracked_resources()
        if self is HealthCheckCoverageScope.ORG_WIDE:
            return org_wide()
        if self is HealthCheckCoverageScope.SOURCE_COMPARISON:
            return source_comparison()
