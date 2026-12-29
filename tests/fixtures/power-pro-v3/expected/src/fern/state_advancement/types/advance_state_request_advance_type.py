

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AdvanceStateRequestAdvanceType(enum.StrEnum):
    DAY = "day"
    WEEK = "week"

    def visit(self, day: typing.Callable[[], T_Result], week: typing.Callable[[], T_Result]) -> T_Result:
        if self is AdvanceStateRequestAdvanceType.DAY:
            return day()
        if self is AdvanceStateRequestAdvanceType.WEEK:
            return week()
