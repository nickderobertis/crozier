

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefExplainedRangeInfoGeoQueryCoverage(enum.StrEnum):
    NONE = "NONE"
    PARTIAL = "PARTIAL"
    FULL = "FULL"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        partial: typing.Callable[[], T_Result],
        full: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefExplainedRangeInfoGeoQueryCoverage.NONE:
            return none()
        if self is RepositoryWebrefExplainedRangeInfoGeoQueryCoverage.PARTIAL:
            return partial()
        if self is RepositoryWebrefExplainedRangeInfoGeoQueryCoverage.FULL:
            return full()
