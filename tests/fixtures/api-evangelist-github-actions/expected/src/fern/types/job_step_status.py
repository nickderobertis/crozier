

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class JobStepStatus(enum.StrEnum):
    QUEUED = "queued"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"

    def visit(
        self,
        queued: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is JobStepStatus.QUEUED:
            return queued()
        if self is JobStepStatus.IN_PROGRESS:
            return in_progress()
        if self is JobStepStatus.COMPLETED:
            return completed()
