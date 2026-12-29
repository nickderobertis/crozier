

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventSessionGoalType(enum.StrEnum):
    SESSION_GOAL = "session.goal"

    def visit(self, session_goal: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventSessionGoalType.SESSION_GOAL:
            return session_goal()
