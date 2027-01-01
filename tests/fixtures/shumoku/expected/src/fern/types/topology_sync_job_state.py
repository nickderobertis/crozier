

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TopologySyncJobState(enum.StrEnum):
    RUNNING = "running"
    DONE = "done"
    FAILED = "failed"
    CANCELLED = "cancelled"

    def visit(
        self,
        running: typing.Callable[[], T_Result],
        done: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TopologySyncJobState.RUNNING:
            return running()
        if self is TopologySyncJobState.DONE:
            return done()
        if self is TopologySyncJobState.FAILED:
            return failed()
        if self is TopologySyncJobState.CANCELLED:
            return cancelled()
