

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetAuditsRequestTimePeriod(enum.StrEnum):
    DAY = "DAY"
    WEEK = "WEEK"

    def visit(self, day: typing.Callable[[], T_Result], week: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetAuditsRequestTimePeriod.DAY:
            return day()
        if self is GetAuditsRequestTimePeriod.WEEK:
            return week()
