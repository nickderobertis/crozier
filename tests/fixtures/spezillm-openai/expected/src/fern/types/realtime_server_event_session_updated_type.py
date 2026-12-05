

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventSessionUpdatedType(enum.StrEnum):
    """
    The event type, must be `session.updated`.
    """

    SESSION_UPDATED = "session.updated"

    def visit(self, session_updated: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventSessionUpdatedType.SESSION_UPDATED:
            return session_updated()
