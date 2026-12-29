

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExperimentMetricTimeseriesField(enum.StrEnum):
    """
    The field to aggregate for the numerator of the metric. Required when 'aggregator' = 'sum', otherwise omitted
    """

    REVENUE = "revenue"
    VALUE = "value"

    def visit(self, revenue: typing.Callable[[], T_Result], value: typing.Callable[[], T_Result]) -> T_Result:
        if self is ExperimentMetricTimeseriesField.REVENUE:
            return revenue()
        if self is ExperimentMetricTimeseriesField.VALUE:
            return value()
