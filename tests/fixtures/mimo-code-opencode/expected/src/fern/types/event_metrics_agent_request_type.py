

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventMetricsAgentRequestType(enum.StrEnum):
    METRICS_AGENT_REQUEST = "metrics.agent_request"

    def visit(self, metrics_agent_request: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventMetricsAgentRequestType.METRICS_AGENT_REQUEST:
            return metrics_agent_request()
