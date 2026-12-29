

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListWorkflowRunsRequestStatus(enum.StrEnum):
    COMPLETED = "completed"
    ACTION_REQUIRED = "action_required"
    CANCELLED = "cancelled"
    FAILURE = "failure"
    NEUTRAL = "neutral"
    SKIPPED = "skipped"
    STALE = "stale"
    SUCCESS = "success"
    TIMED_OUT = "timed_out"
    IN_PROGRESS = "in_progress"
    QUEUED = "queued"
    REQUESTED = "requested"
    WAITING = "waiting"
    PENDING = "pending"

    def visit(
        self,
        completed: typing.Callable[[], T_Result],
        action_required: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        failure: typing.Callable[[], T_Result],
        neutral: typing.Callable[[], T_Result],
        skipped: typing.Callable[[], T_Result],
        stale: typing.Callable[[], T_Result],
        success: typing.Callable[[], T_Result],
        timed_out: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        queued: typing.Callable[[], T_Result],
        requested: typing.Callable[[], T_Result],
        waiting: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ListWorkflowRunsRequestStatus.COMPLETED:
            return completed()
        if self is ListWorkflowRunsRequestStatus.ACTION_REQUIRED:
            return action_required()
        if self is ListWorkflowRunsRequestStatus.CANCELLED:
            return cancelled()
        if self is ListWorkflowRunsRequestStatus.FAILURE:
            return failure()
        if self is ListWorkflowRunsRequestStatus.NEUTRAL:
            return neutral()
        if self is ListWorkflowRunsRequestStatus.SKIPPED:
            return skipped()
        if self is ListWorkflowRunsRequestStatus.STALE:
            return stale()
        if self is ListWorkflowRunsRequestStatus.SUCCESS:
            return success()
        if self is ListWorkflowRunsRequestStatus.TIMED_OUT:
            return timed_out()
        if self is ListWorkflowRunsRequestStatus.IN_PROGRESS:
            return in_progress()
        if self is ListWorkflowRunsRequestStatus.QUEUED:
            return queued()
        if self is ListWorkflowRunsRequestStatus.REQUESTED:
            return requested()
        if self is ListWorkflowRunsRequestStatus.WAITING:
            return waiting()
        if self is ListWorkflowRunsRequestStatus.PENDING:
            return pending()
