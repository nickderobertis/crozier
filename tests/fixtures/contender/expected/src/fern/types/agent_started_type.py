

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AgentStartedType(enum.StrEnum):
    AGENT_STARTED = "agent_started"

    def visit(self, agent_started: typing.Callable[[], T_Result]) -> T_Result:
        if self is AgentStartedType.AGENT_STARTED:
            return agent_started()
