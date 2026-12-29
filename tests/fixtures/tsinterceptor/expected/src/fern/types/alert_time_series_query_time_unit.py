

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AlertTimeSeriesQueryTimeUnit(enum.StrEnum):
    """
    The time unit to group by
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
        if self is AlertTimeSeriesQueryTimeUnit.HOUR:
            return hour()
        if self is AlertTimeSeriesQueryTimeUnit.DAY:
            return day()
        if self is AlertTimeSeriesQueryTimeUnit.WEEK:
            return week()
        if self is AlertTimeSeriesQueryTimeUnit.MONTH:
            return month()
