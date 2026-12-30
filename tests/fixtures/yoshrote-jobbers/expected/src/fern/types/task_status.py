

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TaskStatus(enum.StrEnum):
    """
    Enumeration of task statuses.
    """

    UNSUBMITTED = "unsubmitted"
    SUBMITTED = "submitted"
    STARTED = "started"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    STALLED = "stalled"
    FAILED = "failed"
    DROPPED = "dropped"
    SCHEDULED = "scheduled"

    def visit(
        self,
        unsubmitted: typing.Callable[[], T_Result],
        submitted: typing.Callable[[], T_Result],
        started: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        stalled: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        dropped: typing.Callable[[], T_Result],
        scheduled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TaskStatus.UNSUBMITTED:
            return unsubmitted()
        if self is TaskStatus.SUBMITTED:
            return submitted()
        if self is TaskStatus.STARTED:
            return started()
        if self is TaskStatus.COMPLETED:
            return completed()
        if self is TaskStatus.CANCELLED:
            return cancelled()
        if self is TaskStatus.STALLED:
            return stalled()
        if self is TaskStatus.FAILED:
            return failed()
        if self is TaskStatus.DROPPED:
            return dropped()
        if self is TaskStatus.SCHEDULED:
            return scheduled()
