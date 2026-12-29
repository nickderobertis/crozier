

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventSessionErrorType(enum.StrEnum):
    SESSION_ERROR = "session.error"

    def visit(self, session_error: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventSessionErrorType.SESSION_ERROR:
            return session_error()
