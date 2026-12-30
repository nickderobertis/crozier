

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class InteractionServiceV1GetCountsRequestMetricsItem(enum.StrEnum):
    COUNTER_METRIC_UNSPECIFIED = "COUNTER_METRIC_UNSPECIFIED"
    COUNTER_METRIC_LIKE = "COUNTER_METRIC_LIKE"
    COUNTER_METRIC_WATCH = "COUNTER_METRIC_WATCH"

    def visit(
        self,
        counter_metric_unspecified: typing.Callable[[], T_Result],
        counter_metric_like: typing.Callable[[], T_Result],
        counter_metric_watch: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InteractionServiceV1GetCountsRequestMetricsItem.COUNTER_METRIC_UNSPECIFIED:
            return counter_metric_unspecified()
        if self is InteractionServiceV1GetCountsRequestMetricsItem.COUNTER_METRIC_LIKE:
            return counter_metric_like()
        if self is InteractionServiceV1GetCountsRequestMetricsItem.COUNTER_METRIC_WATCH:
            return counter_metric_watch()
