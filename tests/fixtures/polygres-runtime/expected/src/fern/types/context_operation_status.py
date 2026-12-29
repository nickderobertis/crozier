

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextOperationStatus(enum.StrEnum):
    QUEUED = "queued"
    RUNNING = "running"
    CANCEL_REQUESTED = "cancel_requested"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CANCELLED = "cancelled"

    def visit(
        self,
        queued: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        cancel_requested: typing.Callable[[], T_Result],
        succeeded: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContextOperationStatus.QUEUED:
            return queued()
        if self is ContextOperationStatus.RUNNING:
            return running()
        if self is ContextOperationStatus.CANCEL_REQUESTED:
            return cancel_requested()
        if self is ContextOperationStatus.SUCCEEDED:
            return succeeded()
        if self is ContextOperationStatus.FAILED:
            return failed()
        if self is ContextOperationStatus.CANCELLED:
            return cancelled()
