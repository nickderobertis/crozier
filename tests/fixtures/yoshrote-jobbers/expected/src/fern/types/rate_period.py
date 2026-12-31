

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RatePeriod(enum.StrEnum):
    """
    Enumeration of rate limiting periods.
    """

    SECOND = "second"
    MINUTE = "minute"
    HOUR = "hour"
    DAY = "day"

    def visit(
        self,
        second: typing.Callable[[], T_Result],
        minute: typing.Callable[[], T_Result],
        hour: typing.Callable[[], T_Result],
        day: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RatePeriod.SECOND:
            return second()
        if self is RatePeriod.MINUTE:
            return minute()
        if self is RatePeriod.HOUR:
            return hour()
        if self is RatePeriod.DAY:
            return day()
