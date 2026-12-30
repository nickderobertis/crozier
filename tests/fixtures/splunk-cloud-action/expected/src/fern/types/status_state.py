

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StatusState(enum.StrEnum):
    QUEUED = "QUEUED"
    RUNNING = "RUNNING"
    DONE = "DONE"
    FAILED = "FAILED"

    def visit(
        self,
        queued: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        done: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StatusState.QUEUED:
            return queued()
        if self is StatusState.RUNNING:
            return running()
        if self is StatusState.DONE:
            return done()
        if self is StatusState.FAILED:
            return failed()
