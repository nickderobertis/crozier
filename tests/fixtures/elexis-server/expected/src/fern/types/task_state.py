

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TaskState(enum.StrEnum):
    DRAFT = "DRAFT"
    QUEUED = "QUEUED"
    READY = "READY"
    IN_PROGRESS = "IN_PROGRESS"
    CANCELLED = "CANCELLED"
    ON_HOLD = "ON_HOLD"
    COMPLETED = "COMPLETED"
    COMPLETED_WARN = "COMPLETED_WARN"
    COMPLETED_MANUAL = "COMPLETED_MANUAL"
    FAILED = "FAILED"

    def visit(
        self,
        draft: typing.Callable[[], T_Result],
        queued: typing.Callable[[], T_Result],
        ready: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        on_hold: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        completed_warn: typing.Callable[[], T_Result],
        completed_manual: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TaskState.DRAFT:
            return draft()
        if self is TaskState.QUEUED:
            return queued()
        if self is TaskState.READY:
            return ready()
        if self is TaskState.IN_PROGRESS:
            return in_progress()
        if self is TaskState.CANCELLED:
            return cancelled()
        if self is TaskState.ON_HOLD:
            return on_hold()
        if self is TaskState.COMPLETED:
            return completed()
        if self is TaskState.COMPLETED_WARN:
            return completed_warn()
        if self is TaskState.COMPLETED_MANUAL:
            return completed_manual()
        if self is TaskState.FAILED:
            return failed()
