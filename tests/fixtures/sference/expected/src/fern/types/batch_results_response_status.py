

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BatchResultsResponseStatus(enum.StrEnum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BatchResultsResponseStatus.PENDING:
            return pending()
        if self is BatchResultsResponseStatus.RUNNING:
            return running()
        if self is BatchResultsResponseStatus.COMPLETED:
            return completed()
        if self is BatchResultsResponseStatus.FAILED:
            return failed()
        if self is BatchResultsResponseStatus.CANCELLED:
            return cancelled()
