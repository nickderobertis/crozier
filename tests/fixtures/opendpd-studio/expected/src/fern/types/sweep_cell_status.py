

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SweepCellStatus(enum.StrEnum):
    PENDING = "pending"
    QUEUED = "queued"
    RUNNING = "running"
    CANCEL_REQUESTED = "cancel_requested"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CANCELLED = "cancelled"
    INTERRUPTED = "interrupted"
    BLOCKED = "blocked"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        queued: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        cancel_requested: typing.Callable[[], T_Result],
        succeeded: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        interrupted: typing.Callable[[], T_Result],
        blocked: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SweepCellStatus.PENDING:
            return pending()
        if self is SweepCellStatus.QUEUED:
            return queued()
        if self is SweepCellStatus.RUNNING:
            return running()
        if self is SweepCellStatus.CANCEL_REQUESTED:
            return cancel_requested()
        if self is SweepCellStatus.SUCCEEDED:
            return succeeded()
        if self is SweepCellStatus.FAILED:
            return failed()
        if self is SweepCellStatus.CANCELLED:
            return cancelled()
        if self is SweepCellStatus.INTERRUPTED:
            return interrupted()
        if self is SweepCellStatus.BLOCKED:
            return blocked()
