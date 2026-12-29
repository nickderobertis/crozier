

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventMetricsTryBestDetectedType(enum.StrEnum):
    METRICS_TRY_BEST_DETECTED = "metrics.try_best_detected"

    def visit(self, metrics_try_best_detected: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventMetricsTryBestDetectedType.METRICS_TRY_BEST_DETECTED:
            return metrics_try_best_detected()
