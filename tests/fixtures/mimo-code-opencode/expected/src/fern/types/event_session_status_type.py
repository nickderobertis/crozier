

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventSessionStatusType(enum.StrEnum):
    SESSION_STATUS = "session.status"

    def visit(self, session_status: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventSessionStatusType.SESSION_STATUS:
            return session_status()
