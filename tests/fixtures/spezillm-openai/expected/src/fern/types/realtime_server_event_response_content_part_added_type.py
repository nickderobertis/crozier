

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventResponseContentPartAddedType(enum.StrEnum):
    """
    The event type, must be `response.content_part.added`.
    """

    RESPONSE_CONTENT_PART_ADDED = "response.content_part.added"

    def visit(self, response_content_part_added: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventResponseContentPartAddedType.RESPONSE_CONTENT_PART_ADDED:
            return response_content_part_added()
