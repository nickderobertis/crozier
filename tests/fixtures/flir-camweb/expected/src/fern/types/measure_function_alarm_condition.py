

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MeasureFunctionAlarmCondition(enum.StrEnum):
    MATCH = "MATCH"
    ABOVE = "ABOVE"
    BELOW = "BELOW"

    def visit(
        self,
        match: typing.Callable[[], T_Result],
        above: typing.Callable[[], T_Result],
        below: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MeasureFunctionAlarmCondition.MATCH:
            return match()
        if self is MeasureFunctionAlarmCondition.ABOVE:
            return above()
        if self is MeasureFunctionAlarmCondition.BELOW:
            return below()
