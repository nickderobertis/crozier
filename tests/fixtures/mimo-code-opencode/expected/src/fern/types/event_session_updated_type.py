

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventSessionUpdatedType(enum.StrEnum):
    SESSION_UPDATED = "session.updated"

    def visit(self, session_updated: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventSessionUpdatedType.SESSION_UPDATED:
            return session_updated()
