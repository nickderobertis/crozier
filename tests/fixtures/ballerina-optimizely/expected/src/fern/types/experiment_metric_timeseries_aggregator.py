

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExperimentMetricTimeseriesAggregator(enum.StrEnum):
    """
    The aggregation function for the numerator of the metric. 'unique' measures the number of unique visitors/sessions that include the specified Event. 'count' measures the total number of occurrences of Event for the scope (visitor/session). 'sum' is the sum of the 'field' value
    """

    UNIQUE = "unique"
    COUNT = "count"
    SUM = "sum"

    def visit(
        self,
        unique: typing.Callable[[], T_Result],
        count: typing.Callable[[], T_Result],
        sum: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExperimentMetricTimeseriesAggregator.UNIQUE:
            return unique()
        if self is ExperimentMetricTimeseriesAggregator.COUNT:
            return count()
        if self is ExperimentMetricTimeseriesAggregator.SUM:
            return sum()
