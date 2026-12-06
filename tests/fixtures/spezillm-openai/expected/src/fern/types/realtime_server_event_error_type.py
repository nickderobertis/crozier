

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventErrorType(enum.StrEnum):
    """
    The event type, must be `error`.
    """

    ERROR = "error"

    def visit(self, error: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventErrorType.ERROR:
            return error()
