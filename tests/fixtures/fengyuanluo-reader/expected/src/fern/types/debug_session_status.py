

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DebugSessionStatus(enum.StrEnum):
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
        if self is DebugSessionStatus.PENDING:
            return pending()
        if self is DebugSessionStatus.RUNNING:
            return running()
        if self is DebugSessionStatus.SUCCEEDED:
            return succeeded()
        if self is DebugSessionStatus.FAILED:
            return failed()
        if self is DebugSessionStatus.CANCELLED:
            return cancelled()
