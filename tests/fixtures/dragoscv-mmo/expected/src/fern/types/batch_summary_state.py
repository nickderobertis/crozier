

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BatchSummaryState(enum.StrEnum):
    RUNNING = "running"
    DONE = "done"
    ERROR = "error"

    def visit(
        self,
        running: typing.Callable[[], T_Result],
        done: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BatchSummaryState.RUNNING:
            return running()
        if self is BatchSummaryState.DONE:
            return done()
        if self is BatchSummaryState.ERROR:
            return error()
