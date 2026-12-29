

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WorkoutSessionStatus(enum.StrEnum):
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    ABANDONED = "ABANDONED"

    def visit(
        self,
        in_progress: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        abandoned: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WorkoutSessionStatus.IN_PROGRESS:
            return in_progress()
        if self is WorkoutSessionStatus.COMPLETED:
            return completed()
        if self is WorkoutSessionStatus.ABANDONED:
            return abandoned()
