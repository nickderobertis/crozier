

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MusicChartType(enum.StrEnum):
    """
    Represents which music chart to pull entries from, if any
    """

    NONE = "None"
    CURRENT = "Current"
    WEEK = "Week"
    MONTH = "Month"
    YEAR = "Year"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        current: typing.Callable[[], T_Result],
        week: typing.Callable[[], T_Result],
        month: typing.Callable[[], T_Result],
        year: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MusicChartType.NONE:
            return none()
        if self is MusicChartType.CURRENT:
            return current()
        if self is MusicChartType.WEEK:
            return week()
        if self is MusicChartType.MONTH:
            return month()
        if self is MusicChartType.YEAR:
            return year()
