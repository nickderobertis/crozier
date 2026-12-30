

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ToolCallStatusStatus(enum.StrEnum):
    QUEUED = "queued"
    PREPARING = "preparing"
    RUNNING = "running"
    FINISHED = "finished"
    FAILED = "failed"

    def visit(
        self,
        queued: typing.Callable[[], T_Result],
        preparing: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        finished: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ToolCallStatusStatus.QUEUED:
            return queued()
        if self is ToolCallStatusStatus.PREPARING:
            return preparing()
        if self is ToolCallStatusStatus.RUNNING:
            return running()
        if self is ToolCallStatusStatus.FINISHED:
            return finished()
        if self is ToolCallStatusStatus.FAILED:
            return failed()
