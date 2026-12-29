

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AgentDoneType(enum.StrEnum):
    AGENT_DONE = "agent_done"

    def visit(self, agent_done: typing.Callable[[], T_Result]) -> T_Result:
        if self is AgentDoneType.AGENT_DONE:
            return agent_done()
