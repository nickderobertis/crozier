

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TaskExecutionState(enum.StrEnum):
    """
    * `WAITING` - WAITING
    * `RUNNING` - RUNNING
    * `SUCCESS` - SUCCESS
    * `ERROR` - ERROR
    """

    WAITING = "WAITING"
    RUNNING = "RUNNING"
    SUCCESS = "SUCCESS"
    ERROR = "ERROR"

    def visit(
        self,
        waiting: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        success: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TaskExecutionState.WAITING:
            return waiting()
        if self is TaskExecutionState.RUNNING:
            return running()
        if self is TaskExecutionState.SUCCESS:
            return success()
        if self is TaskExecutionState.ERROR:
            return error()
