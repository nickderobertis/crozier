

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudMlV1HyperparameterSpecGoal(enum.StrEnum):
    """
    Required. The type of goal to use for tuning. Available types are `MAXIMIZE` and `MINIMIZE`. Defaults to `MAXIMIZE`.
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
        if self is GoogleCloudMlV1HyperparameterSpecGoal.GOAL_TYPE_UNSPECIFIED:
            return goal_type_unspecified()
        if self is GoogleCloudMlV1HyperparameterSpecGoal.MAXIMIZE:
            return maximize()
        if self is GoogleCloudMlV1HyperparameterSpecGoal.MINIMIZE:
            return minimize()
