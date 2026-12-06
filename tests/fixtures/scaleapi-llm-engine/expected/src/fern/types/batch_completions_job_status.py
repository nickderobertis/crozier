

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BatchCompletionsJobStatus(enum.StrEnum):
    QUEUED = "queued"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"
    UNKNOWN = "unknown"

    def visit(
        self,
        queued: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BatchCompletionsJobStatus.QUEUED:
            return queued()
        if self is BatchCompletionsJobStatus.RUNNING:
            return running()
        if self is BatchCompletionsJobStatus.COMPLETED:
            return completed()
        if self is BatchCompletionsJobStatus.FAILED:
            return failed()
        if self is BatchCompletionsJobStatus.CANCELLED:
            return cancelled()
        if self is BatchCompletionsJobStatus.UNKNOWN:
            return unknown()
