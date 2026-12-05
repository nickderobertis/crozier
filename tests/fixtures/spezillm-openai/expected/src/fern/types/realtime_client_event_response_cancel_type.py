

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeClientEventResponseCancelType(enum.StrEnum):
    """
    The event type, must be `response.cancel`.
    """

    RESPONSE_CANCEL = "response.cancel"

    def visit(self, response_cancel: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeClientEventResponseCancelType.RESPONSE_CANCEL:
            return response_cancel()
