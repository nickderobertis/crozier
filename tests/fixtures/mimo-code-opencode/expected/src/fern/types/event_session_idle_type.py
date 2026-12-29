

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventSessionIdleType(enum.StrEnum):
    SESSION_IDLE = "session.idle"

    def visit(self, session_idle: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventSessionIdleType.SESSION_IDLE:
            return session_idle()
