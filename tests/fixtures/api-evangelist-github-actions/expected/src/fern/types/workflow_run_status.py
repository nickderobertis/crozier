

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WorkflowRunStatus(enum.StrEnum):
    QUEUED = "queued"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    WAITING = "waiting"
    REQUESTED = "requested"
    PENDING = "pending"

    def visit(
        self,
        queued: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        waiting: typing.Callable[[], T_Result],
        requested: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WorkflowRunStatus.QUEUED:
            return queued()
        if self is WorkflowRunStatus.IN_PROGRESS:
            return in_progress()
        if self is WorkflowRunStatus.COMPLETED:
            return completed()
        if self is WorkflowRunStatus.WAITING:
            return waiting()
        if self is WorkflowRunStatus.REQUESTED:
            return requested()
        if self is WorkflowRunStatus.PENDING:
            return pending()
