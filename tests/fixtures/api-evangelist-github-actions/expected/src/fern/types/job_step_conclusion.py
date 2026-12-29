

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class JobStepConclusion(enum.StrEnum):
    FAILURE = "failure"
    SKIPPED = "skipped"
    SUCCESS = "success"
    CANCELLED = "cancelled"

    def visit(
        self,
        failure: typing.Callable[[], T_Result],
        skipped: typing.Callable[[], T_Result],
        success: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is JobStepConclusion.FAILURE:
            return failure()
        if self is JobStepConclusion.SKIPPED:
            return skipped()
        if self is JobStepConclusion.SUCCESS:
            return success()
        if self is JobStepConclusion.CANCELLED:
            return cancelled()
