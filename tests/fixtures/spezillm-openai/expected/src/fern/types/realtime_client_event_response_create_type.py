

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeClientEventResponseCreateType(enum.StrEnum):
    """
    The event type, must be `response.create`.
    """

    RESPONSE_CREATE = "response.create"

    def visit(self, response_create: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeClientEventResponseCreateType.RESPONSE_CREATE:
            return response_create()
