

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExperimentMetricTimeseriesWinningDirection(enum.StrEnum):
    """
    The winning direction of this metric
    """

    INCREASING = "increasing"
    DECREASING = "decreasing"

    def visit(self, increasing: typing.Callable[[], T_Result], decreasing: typing.Callable[[], T_Result]) -> T_Result:
        if self is ExperimentMetricTimeseriesWinningDirection.INCREASING:
            return increasing()
        if self is ExperimentMetricTimeseriesWinningDirection.DECREASING:
            return decreasing()
