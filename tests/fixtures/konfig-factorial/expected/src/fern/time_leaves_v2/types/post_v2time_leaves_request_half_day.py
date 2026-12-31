

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostV2TimeLeavesRequestHalfDay(enum.StrEnum):
    BEGGINING_OF_DAY = "beggining_of_day"
    END_OF_DAY = "end_of_day"

    def visit(
        self, beggining_of_day: typing.Callable[[], T_Result], end_of_day: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is PostV2TimeLeavesRequestHalfDay.BEGGINING_OF_DAY:
            return beggining_of_day()
        if self is PostV2TimeLeavesRequestHalfDay.END_OF_DAY:
            return end_of_day()
