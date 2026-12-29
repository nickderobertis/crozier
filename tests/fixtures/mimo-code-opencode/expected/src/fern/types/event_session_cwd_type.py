

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventSessionCwdType(enum.StrEnum):
    SESSION_CWD = "session.cwd"

    def visit(self, session_cwd: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventSessionCwdType.SESSION_CWD:
            return session_cwd()
