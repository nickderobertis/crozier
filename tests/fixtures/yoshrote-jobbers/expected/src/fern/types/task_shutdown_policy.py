

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TaskShutdownPolicy(enum.StrEnum):
    """
    Possible ways to handle tasks when the worker is being shut down.
    """

    CONTINUE = "continue"
    STOP = "stop"
    RESUBMIT = "resubmit"

    def visit(
        self,
        continue_: typing.Callable[[], T_Result],
        stop: typing.Callable[[], T_Result],
        resubmit: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TaskShutdownPolicy.CONTINUE:
            return continue_()
        if self is TaskShutdownPolicy.STOP:
            return stop()
        if self is TaskShutdownPolicy.RESUBMIT:
            return resubmit()
