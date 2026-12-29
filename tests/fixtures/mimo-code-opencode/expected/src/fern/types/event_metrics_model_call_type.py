

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventMetricsModelCallType(enum.StrEnum):
    METRICS_MODEL_CALL = "metrics.model_call"

    def visit(self, metrics_model_call: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventMetricsModelCallType.METRICS_MODEL_CALL:
            return metrics_model_call()
