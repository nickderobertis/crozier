

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TaskStatus(enum.StrEnum):
    PENDING = "pending"
    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CANCELLED = "cancelled"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        succeeded: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TaskStatus.PENDING:
            return pending()
        if self is TaskStatus.RUNNING:
            return running()
        if self is TaskStatus.SUCCEEDED:
            return succeeded()
        if self is TaskStatus.FAILED:
            return failed()
        if self is TaskStatus.CANCELLED:
            return cancelled()
