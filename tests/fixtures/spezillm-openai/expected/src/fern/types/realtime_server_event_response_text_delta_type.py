

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventResponseTextDeltaType(enum.StrEnum):
    """
    The event type, must be `response.text.delta`.
    """

    RESPONSE_TEXT_DELTA = "response.text.delta"

    def visit(self, response_text_delta: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventResponseTextDeltaType.RESPONSE_TEXT_DELTA:
            return response_text_delta()
