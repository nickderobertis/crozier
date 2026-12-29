

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventSessionCreatedType(enum.StrEnum):
    SESSION_CREATED = "session.created"

    def visit(self, session_created: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventSessionCreatedType.SESSION_CREATED:
            return session_created()
