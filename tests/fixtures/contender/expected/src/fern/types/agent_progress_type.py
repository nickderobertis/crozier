

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AgentProgressType(enum.StrEnum):
    AGENT_PROGRESS = "agent_progress"

    def visit(self, agent_progress: typing.Callable[[], T_Result]) -> T_Result:
        if self is AgentProgressType.AGENT_PROGRESS:
            return agent_progress()
