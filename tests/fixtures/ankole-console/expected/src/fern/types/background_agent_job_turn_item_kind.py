

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BackgroundAgentJobTurnItemKind(enum.StrEnum):
    AGENT = "agent"
    COMPACTION = "compaction"

    def visit(self, agent: typing.Callable[[], T_Result], compaction: typing.Callable[[], T_Result]) -> T_Result:
        if self is BackgroundAgentJobTurnItemKind.AGENT:
            return agent()
        if self is BackgroundAgentJobTurnItemKind.COMPACTION:
            return compaction()
