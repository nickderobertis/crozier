

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TopologySyncJobResultJobState(enum.StrEnum):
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
        if self is TopologySyncJobResultJobState.RUNNING:
            return running()
        if self is TopologySyncJobResultJobState.DONE:
            return done()
        if self is TopologySyncJobResultJobState.FAILED:
            return failed()
        if self is TopologySyncJobResultJobState.CANCELLED:
            return cancelled()
