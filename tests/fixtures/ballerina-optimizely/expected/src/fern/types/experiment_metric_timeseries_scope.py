

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExperimentMetricTimeseriesScope(enum.StrEnum):
    """
    Specifies how Events should be grouped together. Can also be thought of as the denonimator of the metric. 'session' divides by the number of sessions. "Influenced sessions", or sessions that do not contain a decision Event but carry a decision from a previous session are not included in counts for numerator or denominator. 'visitor' divides by the number of visitors. 'event' divides by the total occurrences (impressions) of the specified Event
    """

    SESSION = "session"
    VISITOR = "visitor"
    EVENT = "event"

    def visit(
        self,
        session: typing.Callable[[], T_Result],
        visitor: typing.Callable[[], T_Result],
        event: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExperimentMetricTimeseriesScope.SESSION:
            return session()
        if self is ExperimentMetricTimeseriesScope.VISITOR:
            return visitor()
        if self is ExperimentMetricTimeseriesScope.EVENT:
            return event()
