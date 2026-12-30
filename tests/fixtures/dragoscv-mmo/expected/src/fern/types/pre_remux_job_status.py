

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PreRemuxJobStatus(enum.StrEnum):
    QUEUED = "queued"
    RUNNING = "running"
    DONE = "done"
    FAILED = "failed"
    SKIPPED = "skipped"

    def visit(
        self,
        queued: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        done: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        skipped: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PreRemuxJobStatus.QUEUED:
            return queued()
        if self is PreRemuxJobStatus.RUNNING:
            return running()
        if self is PreRemuxJobStatus.DONE:
            return done()
        if self is PreRemuxJobStatus.FAILED:
            return failed()
        if self is PreRemuxJobStatus.SKIPPED:
            return skipped()
