

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScanState(enum.StrEnum):
    """
    Scan state of asset.
    """

    NEW = "new"
    ACCEPTED = "accepted"
    QUEUED = "queued"
    DISPATCHED = "dispatched"
    FAILED = "failed"
    FINISHED = "finished"
    IN_PROGRESS = "in-progress"

    def visit(
        self,
        new: typing.Callable[[], T_Result],
        accepted: typing.Callable[[], T_Result],
        queued: typing.Callable[[], T_Result],
        dispatched: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        finished: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ScanState.NEW:
            return new()
        if self is ScanState.ACCEPTED:
            return accepted()
        if self is ScanState.QUEUED:
            return queued()
        if self is ScanState.DISPATCHED:
            return dispatched()
        if self is ScanState.FAILED:
            return failed()
        if self is ScanState.FINISHED:
            return finished()
        if self is ScanState.IN_PROGRESS:
            return in_progress()
