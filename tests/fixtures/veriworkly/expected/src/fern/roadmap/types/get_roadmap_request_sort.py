

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetRoadmapRequestSort(enum.StrEnum):
    NEWEST = "newest"
    OLDEST = "oldest"
    RECENTLY_COMPLETED = "recently-completed"

    def visit(
        self,
        newest: typing.Callable[[], T_Result],
        oldest: typing.Callable[[], T_Result],
        recently_completed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetRoadmapRequestSort.NEWEST:
            return newest()
        if self is GetRoadmapRequestSort.OLDEST:
            return oldest()
        if self is GetRoadmapRequestSort.RECENTLY_COMPLETED:
            return recently_completed()
