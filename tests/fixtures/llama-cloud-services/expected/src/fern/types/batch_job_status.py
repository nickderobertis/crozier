

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BatchJobStatus(enum.StrEnum):
    """
    Status of a batch processing job.
    """

    PENDING = "pending"
    RUNNING = "running"
    DISPATCHED = "dispatched"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        dispatched: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BatchJobStatus.PENDING:
            return pending()
        if self is BatchJobStatus.RUNNING:
            return running()
        if self is BatchJobStatus.DISPATCHED:
            return dispatched()
        if self is BatchJobStatus.COMPLETED:
            return completed()
        if self is BatchJobStatus.FAILED:
            return failed()
        if self is BatchJobStatus.CANCELLED:
            return cancelled()
