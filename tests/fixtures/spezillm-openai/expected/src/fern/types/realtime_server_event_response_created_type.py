

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventResponseCreatedType(enum.StrEnum):
    """
    The event type, must be `response.created`.
    """

    RESPONSE_CREATED = "response.created"

    def visit(self, response_created: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventResponseCreatedType.RESPONSE_CREATED:
            return response_created()
