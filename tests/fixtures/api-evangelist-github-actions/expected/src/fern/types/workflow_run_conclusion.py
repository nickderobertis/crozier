

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WorkflowRunConclusion(enum.StrEnum):
    SUCCESS = "success"
    FAILURE = "failure"
    NEUTRAL = "neutral"
    CANCELLED = "cancelled"
    SKIPPED = "skipped"
    TIMED_OUT = "timed_out"
    ACTION_REQUIRED = "action_required"
    STALE = "stale"

    def visit(
        self,
        success: typing.Callable[[], T_Result],
        failure: typing.Callable[[], T_Result],
        neutral: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        skipped: typing.Callable[[], T_Result],
        timed_out: typing.Callable[[], T_Result],
        action_required: typing.Callable[[], T_Result],
        stale: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WorkflowRunConclusion.SUCCESS:
            return success()
        if self is WorkflowRunConclusion.FAILURE:
            return failure()
        if self is WorkflowRunConclusion.NEUTRAL:
            return neutral()
        if self is WorkflowRunConclusion.CANCELLED:
            return cancelled()
        if self is WorkflowRunConclusion.SKIPPED:
            return skipped()
        if self is WorkflowRunConclusion.TIMED_OUT:
            return timed_out()
        if self is WorkflowRunConclusion.ACTION_REQUIRED:
            return action_required()
        if self is WorkflowRunConclusion.STALE:
            return stale()
