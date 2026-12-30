

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetEventMetricsRequestMeasuresZero(enum.StrEnum):
    COUNT = "count"
    RATE = "rate"

    def visit(self, count: typing.Callable[[], T_Result], rate: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetEventMetricsRequestMeasuresZero.COUNT:
            return count()
        if self is GetEventMetricsRequestMeasuresZero.RATE:
            return rate()
