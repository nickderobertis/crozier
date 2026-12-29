

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExperimentMetricResultsAggregator(enum.StrEnum):
    """
    The aggregation function for the numerator of the metric. 'unique' measures the number of unique visitors/sessions that include the specified Event. 'count' measures the total number of occurrences of Event for the scope (visitor/session). 'sum' is the sum of the 'field' value. 'exit' measures the ratio of sessions with last activation occurring on the target page to the sessions that activated the target page at least once during the session. 'bounce' measures the ratio of sessions that with first and last activation occurring on the target page to the sessions with first activation on the target page. For both 'exit' and 'bounce', the eventId must be the ID of a Page.
    """

    UNIQUE = "unique"
    COUNT = "count"
    SUM = "sum"
    EXIT = "exit"
    BOUNCE = "bounce"

    def visit(
        self,
        unique: typing.Callable[[], T_Result],
        count: typing.Callable[[], T_Result],
        sum: typing.Callable[[], T_Result],
        exit: typing.Callable[[], T_Result],
        bounce: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExperimentMetricResultsAggregator.UNIQUE:
            return unique()
        if self is ExperimentMetricResultsAggregator.COUNT:
            return count()
        if self is ExperimentMetricResultsAggregator.SUM:
            return sum()
        if self is ExperimentMetricResultsAggregator.EXIT:
            return exit()
        if self is ExperimentMetricResultsAggregator.BOUNCE:
            return bounce()
