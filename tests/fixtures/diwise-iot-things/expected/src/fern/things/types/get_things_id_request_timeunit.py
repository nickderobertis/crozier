

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetThingsIdRequestTimeunit(enum.StrEnum):
    HOUR = "hour"
    DAY = "day"

    def visit(self, hour: typing.Callable[[], T_Result], day: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetThingsIdRequestTimeunit.HOUR:
            return hour()
        if self is GetThingsIdRequestTimeunit.DAY:
            return day()
