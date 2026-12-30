

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExecutionRequestState(enum.StrEnum):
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
        if self is ExecutionRequestState.RUNNING:
            return running()
        if self is ExecutionRequestState.SUCCESS:
            return success()
        if self is ExecutionRequestState.ERROR:
            return error()
        if self is ExecutionRequestState.WAITING:
            return waiting()
        if self is ExecutionRequestState.IDLE:
            return idle()
        if self is ExecutionRequestState.PAUSED:
            return paused()
        if self is ExecutionRequestState.DELAYED:
            return delayed()
        if self is ExecutionRequestState.CANCELLED:
            return cancelled()
