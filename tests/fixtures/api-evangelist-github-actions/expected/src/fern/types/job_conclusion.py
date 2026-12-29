

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class JobConclusion(enum.StrEnum):
    SUCCESS = "success"
    FAILURE = "failure"
    NEUTRAL = "neutral"
    CANCELLED = "cancelled"
    SKIPPED = "skipped"
    TIMED_OUT = "timed_out"
    ACTION_REQUIRED = "action_required"

    def visit(
        self,
        success: typing.Callable[[], T_Result],
        failure: typing.Callable[[], T_Result],
        neutral: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        skipped: typing.Callable[[], T_Result],
        timed_out: typing.Callable[[], T_Result],
        action_required: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is JobConclusion.SUCCESS:
            return success()
        if self is JobConclusion.FAILURE:
            return failure()
        if self is JobConclusion.NEUTRAL:
            return neutral()
        if self is JobConclusion.CANCELLED:
            return cancelled()
        if self is JobConclusion.SKIPPED:
            return skipped()
        if self is JobConclusion.TIMED_OUT:
            return timed_out()
        if self is JobConclusion.ACTION_REQUIRED:
            return action_required()
