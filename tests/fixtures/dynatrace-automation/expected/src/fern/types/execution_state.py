

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExecutionState(enum.StrEnum):
    """
    * `RUNNING` - RUNNING
    * `SUCCESS` - SUCCESS
    * `ERROR` - ERROR
    * `WAITING` - WAITING
    * `IDLE` - IDLE
    * `PAUSED` - PAUSED
    * `DELAYED` - DELAYED
    * `CANCELLED` - CANCELLED
    """

    RUNNING = "RUNNING"
    SUCCESS = "SUCCESS"
    ERROR = "ERROR"
    WAITING = "WAITING"
    IDLE = "IDLE"
    PAUSED = "PAUSED"
    DELAYED = "DELAYED"
    CANCELLED = "CANCELLED"

    def visit(
        self,
        running: typing.Callable[[], T_Result],
        success: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        waiting: typing.Callable[[], T_Result],
        idle: typing.Callable[[], T_Result],
        paused: typing.Callable[[], T_Result],
        delayed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExecutionState.RUNNING:
            return running()
        if self is ExecutionState.SUCCESS:
            return success()
        if self is ExecutionState.ERROR:
            return error()
        if self is ExecutionState.WAITING:
            return waiting()
        if self is ExecutionState.IDLE:
            return idle()
        if self is ExecutionState.PAUSED:
            return paused()
        if self is ExecutionState.DELAYED:
            return delayed()
        if self is ExecutionState.CANCELLED:
            return cancelled()
