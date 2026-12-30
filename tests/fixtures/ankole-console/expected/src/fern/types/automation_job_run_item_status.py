

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AutomationJobRunItemStatus(enum.StrEnum):
    QUEUED = "queued"
    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CANCELLED = "cancelled"

    def visit(
        self,
        queued: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        succeeded: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AutomationJobRunItemStatus.QUEUED:
            return queued()
        if self is AutomationJobRunItemStatus.RUNNING:
            return running()
        if self is AutomationJobRunItemStatus.SUCCEEDED:
            return succeeded()
        if self is AutomationJobRunItemStatus.FAILED:
            return failed()
        if self is AutomationJobRunItemStatus.CANCELLED:
            return cancelled()
