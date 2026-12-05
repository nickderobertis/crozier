

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventResponseTextDoneType(enum.StrEnum):
    """
    The event type, must be `response.text.done`.
    """

    RESPONSE_TEXT_DONE = "response.text.done"

    def visit(self, response_text_done: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventResponseTextDoneType.RESPONSE_TEXT_DONE:
            return response_text_done()
