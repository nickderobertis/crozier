

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CreateRunResponseStatus(enum.StrEnum):
    QUEUED = "queued"
    PENDING = "pending"
    RUNNING = "running"
    SUCCESS = "success"
    ERROR = "error"
    CANCELLED = "cancelled"
    INTERRUPTED = "interrupted"
    TIMEOUT = "timeout"

    def visit(
        self,
        queued: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        success: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        interrupted: typing.Callable[[], T_Result],
        timeout: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateRunResponseStatus.QUEUED:
            return queued()
        if self is CreateRunResponseStatus.PENDING:
            return pending()
        if self is CreateRunResponseStatus.RUNNING:
            return running()
        if self is CreateRunResponseStatus.SUCCESS:
            return success()
        if self is CreateRunResponseStatus.ERROR:
            return error()
        if self is CreateRunResponseStatus.CANCELLED:
            return cancelled()
        if self is CreateRunResponseStatus.INTERRUPTED:
            return interrupted()
        if self is CreateRunResponseStatus.TIMEOUT:
            return timeout()
