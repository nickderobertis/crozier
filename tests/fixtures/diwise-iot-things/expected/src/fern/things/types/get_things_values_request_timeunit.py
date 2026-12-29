

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetThingsValuesRequestTimeunit(enum.StrEnum):
    HOUR = "hour"
    DAY = "day"

    def visit(self, hour: typing.Callable[[], T_Result], day: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetThingsValuesRequestTimeunit.HOUR:
            return hour()
        if self is GetThingsValuesRequestTimeunit.DAY:
            return day()
