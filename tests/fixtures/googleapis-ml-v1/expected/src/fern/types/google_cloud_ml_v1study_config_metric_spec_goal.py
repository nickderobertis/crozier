

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudMlV1StudyConfigMetricSpecGoal(enum.StrEnum):
    """
    Required. The optimization goal of the metric.
    """

    GOAL_TYPE_UNSPECIFIED = "GOAL_TYPE_UNSPECIFIED"
    MAXIMIZE = "MAXIMIZE"
    MINIMIZE = "MINIMIZE"

    def visit(
        self,
        goal_type_unspecified: typing.Callable[[], T_Result],
        maximize: typing.Callable[[], T_Result],
        minimize: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudMlV1StudyConfigMetricSpecGoal.GOAL_TYPE_UNSPECIFIED:
            return goal_type_unspecified()
        if self is GoogleCloudMlV1StudyConfigMetricSpecGoal.MAXIMIZE:
            return maximize()
        if self is GoogleCloudMlV1StudyConfigMetricSpecGoal.MINIMIZE:
            return minimize()
