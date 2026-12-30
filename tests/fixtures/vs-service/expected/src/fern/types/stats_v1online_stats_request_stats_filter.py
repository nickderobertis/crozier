

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StatsV1OnlineStatsRequestStatsFilter(enum.StrEnum):
    """
    Different filter for sorting values, if unspecified returns data filter by day
    """

    UNSPECIFIED = "UNSPECIFIED"
    HOURS = "HOURS"
    DAY = "DAY"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        hours: typing.Callable[[], T_Result],
        day: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StatsV1OnlineStatsRequestStatsFilter.UNSPECIFIED:
            return unspecified()
        if self is StatsV1OnlineStatsRequestStatsFilter.HOURS:
            return hours()
        if self is StatsV1OnlineStatsRequestStatsFilter.DAY:
            return day()
