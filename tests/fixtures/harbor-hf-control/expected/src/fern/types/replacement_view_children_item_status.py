

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReplacementViewChildrenItemStatus(enum.StrEnum):
    QUEUED = "queued"
    RUNNING = "running"
    PAUSED = "paused"
    CANCELLED = "cancelled"
    FINISHED = "finished"
    COST_STOPPED = "cost_stopped"

    def visit(
        self,
        queued: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        paused: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        finished: typing.Callable[[], T_Result],
        cost_stopped: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ReplacementViewChildrenItemStatus.QUEUED:
            return queued()
        if self is ReplacementViewChildrenItemStatus.RUNNING:
            return running()
        if self is ReplacementViewChildrenItemStatus.PAUSED:
            return paused()
        if self is ReplacementViewChildrenItemStatus.CANCELLED:
            return cancelled()
        if self is ReplacementViewChildrenItemStatus.FINISHED:
            return finished()
        if self is ReplacementViewChildrenItemStatus.COST_STOPPED:
            return cost_stopped()
