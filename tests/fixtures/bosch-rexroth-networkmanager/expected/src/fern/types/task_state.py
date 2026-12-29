

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TaskState(enum.StrEnum):
    PENDING = "pending"
    FAILED = "failed"
    DONE = "done"
    RUNNING = "running"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        done: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TaskState.PENDING:
            return pending()
        if self is TaskState.FAILED:
            return failed()
        if self is TaskState.DONE:
            return done()
        if self is TaskState.RUNNING:
            return running()
