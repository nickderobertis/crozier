

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CheckTaskItemStatus(enum.StrEnum):
    PENDING = "pending"
    RUNNING = "running"
    PASSED = "passed"
    FAILED = "failed"
    SKIPPED = "skipped"
    CANCELLED = "cancelled"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        passed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        skipped: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CheckTaskItemStatus.PENDING:
            return pending()
        if self is CheckTaskItemStatus.RUNNING:
            return running()
        if self is CheckTaskItemStatus.PASSED:
            return passed()
        if self is CheckTaskItemStatus.FAILED:
            return failed()
        if self is CheckTaskItemStatus.SKIPPED:
            return skipped()
        if self is CheckTaskItemStatus.CANCELLED:
            return cancelled()
