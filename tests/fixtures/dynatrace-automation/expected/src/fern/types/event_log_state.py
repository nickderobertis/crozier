

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventLogState(enum.StrEnum):
    DEACTIVATED = "DEACTIVATED"
    RUNNING = "RUNNING"
    ERROR = "ERROR"
    SUCCESS = "SUCCESS"
    WAITING = "WAITING"
    IDLE = "IDLE"
    PAUSED = "PAUSED"
    DELAYED = "DELAYED"
    CANCELLED = "CANCELLED"
    SKIPPED = "SKIPPED"
    DISCARDED = "DISCARDED"

    def visit(
        self,
        deactivated: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        success: typing.Callable[[], T_Result],
        waiting: typing.Callable[[], T_Result],
        idle: typing.Callable[[], T_Result],
        paused: typing.Callable[[], T_Result],
        delayed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        skipped: typing.Callable[[], T_Result],
        discarded: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventLogState.DEACTIVATED:
            return deactivated()
        if self is EventLogState.RUNNING:
            return running()
        if self is EventLogState.ERROR:
            return error()
        if self is EventLogState.SUCCESS:
            return success()
        if self is EventLogState.WAITING:
            return waiting()
        if self is EventLogState.IDLE:
            return idle()
        if self is EventLogState.PAUSED:
            return paused()
        if self is EventLogState.DELAYED:
            return delayed()
        if self is EventLogState.CANCELLED:
            return cancelled()
        if self is EventLogState.SKIPPED:
            return skipped()
        if self is EventLogState.DISCARDED:
            return discarded()
