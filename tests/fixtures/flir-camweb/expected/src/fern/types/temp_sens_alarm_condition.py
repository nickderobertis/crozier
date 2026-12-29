

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TempSensAlarmCondition(enum.StrEnum):
    ABOVE = "ABOVE"
    BELOW = "BELOW"

    def visit(self, above: typing.Callable[[], T_Result], below: typing.Callable[[], T_Result]) -> T_Result:
        if self is TempSensAlarmCondition.ABOVE:
            return above()
        if self is TempSensAlarmCondition.BELOW:
            return below()
