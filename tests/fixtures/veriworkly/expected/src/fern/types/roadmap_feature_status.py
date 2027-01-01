

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RoadmapFeatureStatus(enum.StrEnum):
    TODO = "todo"
    IN_PROGRESS = "in-progress"
    DONE = "done"

    def visit(
        self,
        todo: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        done: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RoadmapFeatureStatus.TODO:
            return todo()
        if self is RoadmapFeatureStatus.IN_PROGRESS:
            return in_progress()
        if self is RoadmapFeatureStatus.DONE:
            return done()
