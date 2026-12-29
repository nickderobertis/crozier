

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MetricSpecificationV1AggregationType(enum.StrEnum):
    """
    Metric aggregation type.
    """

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
        if self is MetricSpecificationV1AggregationType.NOT_SPECIFIED:
            return not_specified()
        if self is MetricSpecificationV1AggregationType.NONE:
            return none()
        if self is MetricSpecificationV1AggregationType.AVERAGE:
            return average()
        if self is MetricSpecificationV1AggregationType.MINIMUM:
            return minimum()
        if self is MetricSpecificationV1AggregationType.MAXIMUM:
            return maximum()
        if self is MetricSpecificationV1AggregationType.TOTAL:
            return total()
        if self is MetricSpecificationV1AggregationType.COUNT:
            return count()
