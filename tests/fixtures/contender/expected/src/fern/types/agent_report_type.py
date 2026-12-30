

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AgentReportType(enum.StrEnum):
    AGENT_REPORT = "agent_report"

    def visit(self, agent_report: typing.Callable[[], T_Result]) -> T_Result:
        if self is AgentReportType.AGENT_REPORT:
            return agent_report()
