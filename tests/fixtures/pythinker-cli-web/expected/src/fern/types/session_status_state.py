

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SessionStatusState(enum.StrEnum):
    """
    Current session state
    """

    STOPPED = "stopped"
    IDLE = "idle"
    BUSY = "busy"
    RESTARTING = "restarting"
    ERROR = "error"

    def visit(
        self,
        stopped: typing.Callable[[], T_Result],
        idle: typing.Callable[[], T_Result],
        busy: typing.Callable[[], T_Result],
        restarting: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SessionStatusState.STOPPED:
            return stopped()
        if self is SessionStatusState.IDLE:
            return idle()
        if self is SessionStatusState.BUSY:
            return busy()
        if self is SessionStatusState.RESTARTING:
            return restarting()
        if self is SessionStatusState.ERROR:
            return error()
