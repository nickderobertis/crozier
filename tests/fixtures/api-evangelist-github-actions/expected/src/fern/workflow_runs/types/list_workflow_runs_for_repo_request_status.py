

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListWorkflowRunsForRepoRequestStatus(enum.StrEnum):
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
        if self is ListWorkflowRunsForRepoRequestStatus.COMPLETED:
            return completed()
        if self is ListWorkflowRunsForRepoRequestStatus.ACTION_REQUIRED:
            return action_required()
        if self is ListWorkflowRunsForRepoRequestStatus.CANCELLED:
            return cancelled()
        if self is ListWorkflowRunsForRepoRequestStatus.FAILURE:
            return failure()
        if self is ListWorkflowRunsForRepoRequestStatus.NEUTRAL:
            return neutral()
        if self is ListWorkflowRunsForRepoRequestStatus.SKIPPED:
            return skipped()
        if self is ListWorkflowRunsForRepoRequestStatus.STALE:
            return stale()
        if self is ListWorkflowRunsForRepoRequestStatus.SUCCESS:
            return success()
        if self is ListWorkflowRunsForRepoRequestStatus.TIMED_OUT:
            return timed_out()
        if self is ListWorkflowRunsForRepoRequestStatus.IN_PROGRESS:
            return in_progress()
        if self is ListWorkflowRunsForRepoRequestStatus.QUEUED:
            return queued()
        if self is ListWorkflowRunsForRepoRequestStatus.REQUESTED:
            return requested()
        if self is ListWorkflowRunsForRepoRequestStatus.WAITING:
            return waiting()
        if self is ListWorkflowRunsForRepoRequestStatus.PENDING:
            return pending()
