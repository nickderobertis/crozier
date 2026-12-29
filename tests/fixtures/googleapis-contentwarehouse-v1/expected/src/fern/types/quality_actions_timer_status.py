

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityActionsTimerStatus(enum.StrEnum):
    """
    The current status of the timer.
    """

    UNKNOWN_TIMER_STATUS = "UNKNOWN_TIMER_STATUS"
    RUNNING = "RUNNING"
    PAUSED = "PAUSED"
    EXPIRED = "EXPIRED"
    RESET = "RESET"

    def visit(
        self,
        unknown_timer_status: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        paused: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
        reset: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityActionsTimerStatus.UNKNOWN_TIMER_STATUS:
            return unknown_timer_status()
        if self is QualityActionsTimerStatus.RUNNING:
            return running()
        if self is QualityActionsTimerStatus.PAUSED:
            return paused()
        if self is QualityActionsTimerStatus.EXPIRED:
            return expired()
        if self is QualityActionsTimerStatus.RESET:
            return reset()
