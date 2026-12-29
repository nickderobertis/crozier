

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetLeaveDetailsIdResponseDaysItemLeaveType(enum.StrEnum):
    FULL_DAY = "Full Day"
    HALF_DAY_MORNING = "Half Day - Morning"
    HALF_DAY_AFTERNOON = "Half Day - Afternoon"

    def visit(
        self,
        full_day: typing.Callable[[], T_Result],
        half_day_morning: typing.Callable[[], T_Result],
        half_day_afternoon: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetLeaveDetailsIdResponseDaysItemLeaveType.FULL_DAY:
            return full_day()
        if self is GetLeaveDetailsIdResponseDaysItemLeaveType.HALF_DAY_MORNING:
            return half_day_morning()
        if self is GetLeaveDetailsIdResponseDaysItemLeaveType.HALF_DAY_AFTERNOON:
            return half_day_afternoon()
