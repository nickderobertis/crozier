

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventSessionDiffType(enum.StrEnum):
    SESSION_DIFF = "session.diff"

    def visit(self, session_diff: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventSessionDiffType.SESSION_DIFF:
            return session_diff()
