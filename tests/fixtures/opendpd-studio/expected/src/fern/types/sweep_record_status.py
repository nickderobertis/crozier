

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SweepRecordStatus(enum.StrEnum):
    READY = "ready"
    RUNNING = "running"
    COMPLETE = "complete"
    NEEDS_ATTENTION = "needs_attention"
    CANCELLED = "cancelled"
    INTERRUPTED = "interrupted"

    def visit(
        self,
        ready: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        complete: typing.Callable[[], T_Result],
        needs_attention: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        interrupted: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SweepRecordStatus.READY:
            return ready()
        if self is SweepRecordStatus.RUNNING:
            return running()
        if self is SweepRecordStatus.COMPLETE:
            return complete()
        if self is SweepRecordStatus.NEEDS_ATTENTION:
            return needs_attention()
        if self is SweepRecordStatus.CANCELLED:
            return cancelled()
        if self is SweepRecordStatus.INTERRUPTED:
            return interrupted()
