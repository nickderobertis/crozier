

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class JobBatchStatus(enum.StrEnum):
    CREATED = "Created"
    PROCESSING = "Processing"
    COMPLETED = "Completed"
    COMPLETED_WITH_FAILURES = "CompletedWithFailures"
    FAILED = "Failed"
    CANCELLED = "Cancelled"
    ARCHIVED = "Archived"

    def visit(
        self,
        created: typing.Callable[[], T_Result],
        processing: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        completed_with_failures: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        archived: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is JobBatchStatus.CREATED:
            return created()
        if self is JobBatchStatus.PROCESSING:
            return processing()
        if self is JobBatchStatus.COMPLETED:
            return completed()
        if self is JobBatchStatus.COMPLETED_WITH_FAILURES:
            return completed_with_failures()
        if self is JobBatchStatus.FAILED:
            return failed()
        if self is JobBatchStatus.CANCELLED:
            return cancelled()
        if self is JobBatchStatus.ARCHIVED:
            return archived()
