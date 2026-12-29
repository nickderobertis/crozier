

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MetricWinningDirection(enum.StrEnum):
    """
    The winning direction of this metric
    """

    INCREASING = "increasing"
    DECREASING = "decreasing"

    def visit(self, increasing: typing.Callable[[], T_Result], decreasing: typing.Callable[[], T_Result]) -> T_Result:
        if self is MetricWinningDirection.INCREASING:
            return increasing()
        if self is MetricWinningDirection.DECREASING:
            return decreasing()
