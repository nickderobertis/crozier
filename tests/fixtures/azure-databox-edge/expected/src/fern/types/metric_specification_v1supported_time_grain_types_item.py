

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MetricSpecificationV1SupportedTimeGrainTypesItem(enum.StrEnum):
    PT1M = "PT1M"
    PT5M = "PT5M"
    PT15M = "PT15M"
    PT30M = "PT30M"
    PT1H = "PT1H"
    PT6H = "PT6H"
    PT12H = "PT12H"
    PT1D = "PT1D"

    def visit(
        self,
        pt1m: typing.Callable[[], T_Result],
        pt5m: typing.Callable[[], T_Result],
        pt15m: typing.Callable[[], T_Result],
        pt30m: typing.Callable[[], T_Result],
        pt1h: typing.Callable[[], T_Result],
        pt6h: typing.Callable[[], T_Result],
        pt12h: typing.Callable[[], T_Result],
        pt1d: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MetricSpecificationV1SupportedTimeGrainTypesItem.PT1M:
            return pt1m()
        if self is MetricSpecificationV1SupportedTimeGrainTypesItem.PT5M:
            return pt5m()
        if self is MetricSpecificationV1SupportedTimeGrainTypesItem.PT15M:
            return pt15m()
        if self is MetricSpecificationV1SupportedTimeGrainTypesItem.PT30M:
            return pt30m()
        if self is MetricSpecificationV1SupportedTimeGrainTypesItem.PT1H:
            return pt1h()
        if self is MetricSpecificationV1SupportedTimeGrainTypesItem.PT6H:
            return pt6h()
        if self is MetricSpecificationV1SupportedTimeGrainTypesItem.PT12H:
            return pt12h()
        if self is MetricSpecificationV1SupportedTimeGrainTypesItem.PT1D:
            return pt1d()
