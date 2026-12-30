

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class RetrieveAnalyticsRequestInterval(enum.StrEnum):
    """
    The interval to retrieve analytics for. If undefined, defaults to 24h.
    """

    TWENTY_FOUR_H = "24h"
    SEVEN_D = "7d"
    THIRTY_D = "30d"
    NINETY_D = "90d"
    YTD = "ytd"
    ONE_Y = "1y"
    ALL = "all"
    ALL_UNFILTERED = "all_unfiltered"

    def visit(
        self,
        twenty_four_h: typing.Callable[[], T_Result],
        seven_d: typing.Callable[[], T_Result],
        thirty_d: typing.Callable[[], T_Result],
        ninety_d: typing.Callable[[], T_Result],
        ytd: typing.Callable[[], T_Result],
        one_y: typing.Callable[[], T_Result],
        all_: typing.Callable[[], T_Result],
        all_unfiltered: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RetrieveAnalyticsRequestInterval.TWENTY_FOUR_H:
            return twenty_four_h()
        if self is RetrieveAnalyticsRequestInterval.SEVEN_D:
            return seven_d()
        if self is RetrieveAnalyticsRequestInterval.THIRTY_D:
            return thirty_d()
        if self is RetrieveAnalyticsRequestInterval.NINETY_D:
            return ninety_d()
        if self is RetrieveAnalyticsRequestInterval.YTD:
            return ytd()
        if self is RetrieveAnalyticsRequestInterval.ONE_Y:
            return one_y()
        if self is RetrieveAnalyticsRequestInterval.ALL:
            return all_()
        if self is RetrieveAnalyticsRequestInterval.ALL_UNFILTERED:
            return all_unfiltered()
