

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetEventMetricsRequestMeasuresOneItem(enum.StrEnum):
    COUNT = "count"
    RATE = "rate"

    def visit(self, count: typing.Callable[[], T_Result], rate: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetEventMetricsRequestMeasuresOneItem.COUNT:
            return count()
        if self is GetEventMetricsRequestMeasuresOneItem.RATE:
            return rate()
