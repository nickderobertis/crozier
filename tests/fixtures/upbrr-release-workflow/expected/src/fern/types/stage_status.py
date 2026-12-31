

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StageStatus(enum.StrEnum):
    PENDING = "pending"
    QUEUED = "queued"
    READY = "ready"
    BLOCKED = "blocked"
    STALE = "stale"
    FAILED = "failed"
    PARTIAL = "partial"
    SKIPPED = "skipped"
    RUNNING = "running"
    COMPLETED = "completed"
    EXECUTED = "executed"
    INTERRUPTED = "interrupted"
    CANCELED = "canceled"
    UNAVAILABLE = "unavailable"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        queued: typing.Callable[[], T_Result],
        ready: typing.Callable[[], T_Result],
        blocked: typing.Callable[[], T_Result],
        stale: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        partial: typing.Callable[[], T_Result],
        skipped: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        executed: typing.Callable[[], T_Result],
        interrupted: typing.Callable[[], T_Result],
        canceled: typing.Callable[[], T_Result],
        unavailable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StageStatus.PENDING:
            return pending()
        if self is StageStatus.QUEUED:
            return queued()
        if self is StageStatus.READY:
            return ready()
        if self is StageStatus.BLOCKED:
            return blocked()
        if self is StageStatus.STALE:
            return stale()
        if self is StageStatus.FAILED:
            return failed()
        if self is StageStatus.PARTIAL:
            return partial()
        if self is StageStatus.SKIPPED:
            return skipped()
        if self is StageStatus.RUNNING:
            return running()
        if self is StageStatus.COMPLETED:
            return completed()
        if self is StageStatus.EXECUTED:
            return executed()
        if self is StageStatus.INTERRUPTED:
            return interrupted()
        if self is StageStatus.CANCELED:
            return canceled()
        if self is StageStatus.UNAVAILABLE:
            return unavailable()
