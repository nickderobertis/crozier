

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListEventsRequestInterval(enum.StrEnum):
    """
    The interval to retrieve events for. Takes precedence over start and end. If undefined, defaults to 24h.
    """

    TWENTY_FOUR_H = "24h"
    SEVEN_D = "7d"
    THIRTY_D = "30d"
    NINETY_D = "90d"
    YTD = "ytd"
    ONE_Y = "1y"
    ALL = "all"

    def visit(
        self,
        twenty_four_h: typing.Callable[[], T_Result],
        seven_d: typing.Callable[[], T_Result],
        thirty_d: typing.Callable[[], T_Result],
        ninety_d: typing.Callable[[], T_Result],
        ytd: typing.Callable[[], T_Result],
        one_y: typing.Callable[[], T_Result],
        all_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ListEventsRequestInterval.TWENTY_FOUR_H:
            return twenty_four_h()
        if self is ListEventsRequestInterval.SEVEN_D:
            return seven_d()
        if self is ListEventsRequestInterval.THIRTY_D:
            return thirty_d()
        if self is ListEventsRequestInterval.NINETY_D:
            return ninety_d()
        if self is ListEventsRequestInterval.YTD:
            return ytd()
        if self is ListEventsRequestInterval.ONE_Y:
            return one_y()
        if self is ListEventsRequestInterval.ALL:
            return all_()
