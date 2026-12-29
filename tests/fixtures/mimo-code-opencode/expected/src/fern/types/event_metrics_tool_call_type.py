

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventMetricsToolCallType(enum.StrEnum):
    METRICS_TOOL_CALL = "metrics.tool_call"

    def visit(self, metrics_tool_call: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventMetricsToolCallType.METRICS_TOOL_CALL:
            return metrics_tool_call()
