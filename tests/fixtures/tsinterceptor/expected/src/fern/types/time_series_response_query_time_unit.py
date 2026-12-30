

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TimeSeriesResponseQueryTimeUnit(enum.StrEnum):
    """
    The time unit used for grouping
    """

    HOUR = "hour"
    DAY = "day"
    WEEK = "week"
    MONTH = "month"

    def visit(
        self,
        hour: typing.Callable[[], T_Result],
        day: typing.Callable[[], T_Result],
        week: typing.Callable[[], T_Result],
        month: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TimeSeriesResponseQueryTimeUnit.HOUR:
            return hour()
        if self is TimeSeriesResponseQueryTimeUnit.DAY:
            return day()
        if self is TimeSeriesResponseQueryTimeUnit.WEEK:
            return week()
        if self is TimeSeriesResponseQueryTimeUnit.MONTH:
            return month()
