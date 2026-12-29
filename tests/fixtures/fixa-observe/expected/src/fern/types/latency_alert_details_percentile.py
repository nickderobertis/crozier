

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LatencyAlertDetailsPercentile(enum.StrEnum):
    """
    Percentile threshold for latency
    """

    P50 = "p50"
    P90 = "p90"
    P95 = "p95"

    def visit(
        self, p50: typing.Callable[[], T_Result], p90: typing.Callable[[], T_Result], p95: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is LatencyAlertDetailsPercentile.P50:
            return p50()
        if self is LatencyAlertDetailsPercentile.P90:
            return p90()
        if self is LatencyAlertDetailsPercentile.P95:
            return p95()
