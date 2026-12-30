

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class JobOccurrenceStatus(enum.StrEnum):
    PENDING = "Pending"
    SCHEDULED = "Scheduled"
    DUE = "Due"
    BLOCKED = "Blocked"
    RUNNING = "Running"
    RETRY_SCHEDULED = "RetryScheduled"
    COMPLETED = "Completed"
    FAILED = "Failed"
    CANCELLED = "Cancelled"
    PAUSED = "Paused"
    ARCHIVED = "Archived"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        scheduled: typing.Callable[[], T_Result],
        due: typing.Callable[[], T_Result],
        blocked: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        retry_scheduled: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        paused: typing.Callable[[], T_Result],
        archived: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is JobOccurrenceStatus.PENDING:
            return pending()
        if self is JobOccurrenceStatus.SCHEDULED:
            return scheduled()
        if self is JobOccurrenceStatus.DUE:
            return due()
        if self is JobOccurrenceStatus.BLOCKED:
            return blocked()
        if self is JobOccurrenceStatus.RUNNING:
            return running()
        if self is JobOccurrenceStatus.RETRY_SCHEDULED:
            return retry_scheduled()
        if self is JobOccurrenceStatus.COMPLETED:
            return completed()
        if self is JobOccurrenceStatus.FAILED:
            return failed()
        if self is JobOccurrenceStatus.CANCELLED:
            return cancelled()
        if self is JobOccurrenceStatus.PAUSED:
            return paused()
        if self is JobOccurrenceStatus.ARCHIVED:
            return archived()
