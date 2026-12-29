

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventSessionCompactedType(enum.StrEnum):
    SESSION_COMPACTED = "session.compacted"

    def visit(self, session_compacted: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventSessionCompactedType.SESSION_COMPACTED:
            return session_compacted()
