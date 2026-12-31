

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttendanceHalfDay(enum.StrEnum):
    BEGINNING_OF_DAY = "beginning_of_day"
    END_OF_DAY = "end_of_day"

    def visit(
        self, beginning_of_day: typing.Callable[[], T_Result], end_of_day: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AttendanceHalfDay.BEGINNING_OF_DAY:
            return beginning_of_day()
        if self is AttendanceHalfDay.END_OF_DAY:
            return end_of_day()
