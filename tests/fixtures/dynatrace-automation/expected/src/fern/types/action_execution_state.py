

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ActionExecutionState(enum.StrEnum):
    """
    * `WAITING` - WAITING
    * `RUNNING` - RUNNING
    * `SUSPENDED` - SUSPENDED
    * `SUCCESS` - SUCCESS
    * `ERROR` - ERROR
    """

    WAITING = "WAITING"
    RUNNING = "RUNNING"
    SUSPENDED = "SUSPENDED"
    SUCCESS = "SUCCESS"
    ERROR = "ERROR"

    def visit(
        self,
        waiting: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        suspended: typing.Callable[[], T_Result],
        success: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ActionExecutionState.WAITING:
            return waiting()
        if self is ActionExecutionState.RUNNING:
            return running()
        if self is ActionExecutionState.SUSPENDED:
            return suspended()
        if self is ActionExecutionState.SUCCESS:
            return success()
        if self is ActionExecutionState.ERROR:
            return error()
