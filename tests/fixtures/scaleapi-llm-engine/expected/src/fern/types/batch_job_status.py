

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BatchJobStatus(enum.StrEnum):
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    SUCCESS = "SUCCESS"
    FAILURE = "FAILURE"
    CANCELLED = "CANCELLED"
    UNDEFINED = "UNDEFINED"
    TIMEOUT = "TIMEOUT"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        success: typing.Callable[[], T_Result],
        failure: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        undefined: typing.Callable[[], T_Result],
        timeout: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BatchJobStatus.PENDING:
            return pending()
        if self is BatchJobStatus.RUNNING:
            return running()
        if self is BatchJobStatus.SUCCESS:
            return success()
        if self is BatchJobStatus.FAILURE:
            return failure()
        if self is BatchJobStatus.CANCELLED:
            return cancelled()
        if self is BatchJobStatus.UNDEFINED:
            return undefined()
        if self is BatchJobStatus.TIMEOUT:
            return timeout()
