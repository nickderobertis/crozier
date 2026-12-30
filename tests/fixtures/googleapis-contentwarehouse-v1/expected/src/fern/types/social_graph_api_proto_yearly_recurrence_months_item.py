

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphApiProtoYearlyRecurrenceMonthsItem(enum.StrEnum):
    MONTH_UNSPECIFIED = "MONTH_UNSPECIFIED"
    JANUARY = "JANUARY"
    FEBRUARY = "FEBRUARY"
    MARCH = "MARCH"
    APRIL = "APRIL"
    MAY = "MAY"
    JUNE = "JUNE"
    JULY = "JULY"
    AUGUST = "AUGUST"
    SEPTEMBER = "SEPTEMBER"
    OCTOBER = "OCTOBER"
    NOVEMBER = "NOVEMBER"
    DECEMBER = "DECEMBER"

    def visit(
        self,
        month_unspecified: typing.Callable[[], T_Result],
        january: typing.Callable[[], T_Result],
        february: typing.Callable[[], T_Result],
        march: typing.Callable[[], T_Result],
        april: typing.Callable[[], T_Result],
        may: typing.Callable[[], T_Result],
        june: typing.Callable[[], T_Result],
        july: typing.Callable[[], T_Result],
        august: typing.Callable[[], T_Result],
        september: typing.Callable[[], T_Result],
        october: typing.Callable[[], T_Result],
        november: typing.Callable[[], T_Result],
        december: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialGraphApiProtoYearlyRecurrenceMonthsItem.MONTH_UNSPECIFIED:
            return month_unspecified()
        if self is SocialGraphApiProtoYearlyRecurrenceMonthsItem.JANUARY:
            return january()
        if self is SocialGraphApiProtoYearlyRecurrenceMonthsItem.FEBRUARY:
            return february()
        if self is SocialGraphApiProtoYearlyRecurrenceMonthsItem.MARCH:
            return march()
        if self is SocialGraphApiProtoYearlyRecurrenceMonthsItem.APRIL:
            return april()
        if self is SocialGraphApiProtoYearlyRecurrenceMonthsItem.MAY:
            return may()
        if self is SocialGraphApiProtoYearlyRecurrenceMonthsItem.JUNE:
            return june()
        if self is SocialGraphApiProtoYearlyRecurrenceMonthsItem.JULY:
            return july()
        if self is SocialGraphApiProtoYearlyRecurrenceMonthsItem.AUGUST:
            return august()
        if self is SocialGraphApiProtoYearlyRecurrenceMonthsItem.SEPTEMBER:
            return september()
        if self is SocialGraphApiProtoYearlyRecurrenceMonthsItem.OCTOBER:
            return october()
        if self is SocialGraphApiProtoYearlyRecurrenceMonthsItem.NOVEMBER:
            return november()
        if self is SocialGraphApiProtoYearlyRecurrenceMonthsItem.DECEMBER:
            return december()
