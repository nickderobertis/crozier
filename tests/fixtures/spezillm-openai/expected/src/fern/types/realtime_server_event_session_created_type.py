

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventSessionCreatedType(enum.StrEnum):
    """
    The event type, must be `session.created`.
    """

    SESSION_CREATED = "session.created"

    def visit(self, session_created: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventSessionCreatedType.SESSION_CREATED:
            return session_created()
