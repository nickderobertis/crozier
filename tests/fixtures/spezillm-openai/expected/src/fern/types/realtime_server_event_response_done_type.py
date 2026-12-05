

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventResponseDoneType(enum.StrEnum):
    """
    The event type, must be `response.done`.
    """

    RESPONSE_DONE = "response.done"

    def visit(self, response_done: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventResponseDoneType.RESPONSE_DONE:
            return response_done()
