

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BatchResponseStatus(enum.StrEnum):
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
        if self is BatchResponseStatus.PENDING:
            return pending()
        if self is BatchResponseStatus.RUNNING:
            return running()
        if self is BatchResponseStatus.COMPLETED:
            return completed()
        if self is BatchResponseStatus.FAILED:
            return failed()
        if self is BatchResponseStatus.CANCELLED:
            return cancelled()
