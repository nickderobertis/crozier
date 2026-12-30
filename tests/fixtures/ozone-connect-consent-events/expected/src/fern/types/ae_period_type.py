

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AePeriodType(enum.StrEnum):
    """
    A Period may begin from the Consent CreationDateTime if a PeriodStartDate is not provided.

    |Period Type|Description|
    |-----------|-----------|
    |Day|A continuous period of time, consisting of 24 consecutive hours, starting from midnight (00:00:00) and finishing at 23:59:59 of the same day. |
    |Week|A continuous period of time, consisting of seven consecutive days, starting from midnight (00:00:00) and finishing at 23:59:59 of the 7th day. |
    |Month|A continuous period of time starting from midnight (00:00:00) of the first day of a month and finishing at 23:59:59 of the last day of that month.|
    |Year|A continuous period of time, consisting of 12 months.|
    """

    DAY = "Day"
    WEEK = "Week"
    MONTH = "Month"
    YEAR = "Year"

    def visit(
        self,
        day: typing.Callable[[], T_Result],
        week: typing.Callable[[], T_Result],
        month: typing.Callable[[], T_Result],
        year: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AePeriodType.DAY:
            return day()
        if self is AePeriodType.WEEK:
            return week()
        if self is AePeriodType.MONTH:
            return month()
        if self is AePeriodType.YEAR:
            return year()
