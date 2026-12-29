

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnrollmentResponseDataCurrentWorkoutSessionStatus(enum.StrEnum):
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    ABANDONED = "ABANDONED"

    def visit(
        self,
        in_progress: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        abandoned: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnrollmentResponseDataCurrentWorkoutSessionStatus.IN_PROGRESS:
            return in_progress()
        if self is EnrollmentResponseDataCurrentWorkoutSessionStatus.COMPLETED:
            return completed()
        if self is EnrollmentResponseDataCurrentWorkoutSessionStatus.ABANDONED:
            return abandoned()
