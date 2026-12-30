

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunStatus(enum.StrEnum):
    QUEUED = "queued"
    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CANCEL_REQUESTED = "cancel_requested"
    CANCELLED = "cancelled"
    INTERRUPTED = "interrupted"

    def visit(
        self,
        queued: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        succeeded: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        cancel_requested: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        interrupted: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RunStatus.QUEUED:
            return queued()
        if self is RunStatus.RUNNING:
            return running()
        if self is RunStatus.SUCCEEDED:
            return succeeded()
        if self is RunStatus.FAILED:
            return failed()
        if self is RunStatus.CANCEL_REQUESTED:
            return cancel_requested()
        if self is RunStatus.CANCELLED:
            return cancelled()
        if self is RunStatus.INTERRUPTED:
            return interrupted()
