

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MetricSpecificationV1SupportedAggregationTypesItem(enum.StrEnum):
    NOT_SPECIFIED = "NotSpecified"
    NONE = "None"
    AVERAGE = "Average"
    MINIMUM = "Minimum"
    MAXIMUM = "Maximum"
    TOTAL = "Total"
    COUNT = "Count"

    def visit(
        self,
        not_specified: typing.Callable[[], T_Result],
        none: typing.Callable[[], T_Result],
        average: typing.Callable[[], T_Result],
        minimum: typing.Callable[[], T_Result],
        maximum: typing.Callable[[], T_Result],
        total: typing.Callable[[], T_Result],
        count: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MetricSpecificationV1SupportedAggregationTypesItem.NOT_SPECIFIED:
            return not_specified()
        if self is MetricSpecificationV1SupportedAggregationTypesItem.NONE:
            return none()
        if self is MetricSpecificationV1SupportedAggregationTypesItem.AVERAGE:
            return average()
        if self is MetricSpecificationV1SupportedAggregationTypesItem.MINIMUM:
            return minimum()
        if self is MetricSpecificationV1SupportedAggregationTypesItem.MAXIMUM:
            return maximum()
        if self is MetricSpecificationV1SupportedAggregationTypesItem.TOTAL:
            return total()
        if self is MetricSpecificationV1SupportedAggregationTypesItem.COUNT:
            return count()
