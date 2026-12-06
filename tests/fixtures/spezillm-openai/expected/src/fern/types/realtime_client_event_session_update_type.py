

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeClientEventSessionUpdateType(enum.StrEnum):
    """
    The event type, must be `session.update`.
    """

    SESSION_UPDATE = "session.update"

    def visit(self, session_update: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeClientEventSessionUpdateType.SESSION_UPDATE:
            return session_update()
