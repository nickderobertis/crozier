

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeRecurrentUnit(enum.StrEnum):
    NO_UNIT = "NO_UNIT"
    NANOSECOND = "NANOSECOND"
    MICROSECOND = "MICROSECOND"
    MILLISECOND = "MILLISECOND"
    SECOND = "SECOND"
    MINUTE = "MINUTE"
    HOUR = "HOUR"
    DAY = "DAY"
    WEEK = "WEEK"
    TEN_DAY = "TEN_DAY"
    HALF_MONTH = "HALF_MONTH"
    MONTH = "MONTH"
    QUARTER = "QUARTER"
    HALF_YEAR = "HALF_YEAR"
    YEAR = "YEAR"
    DECADE = "DECADE"
    CENTURY = "CENTURY"
    MILLENNIUM = "MILLENNIUM"
    NIGHT = "NIGHT"

    def visit(
        self,
        no_unit: typing.Callable[[], T_Result],
        nanosecond: typing.Callable[[], T_Result],
        microsecond: typing.Callable[[], T_Result],
        millisecond: typing.Callable[[], T_Result],
        second: typing.Callable[[], T_Result],
        minute: typing.Callable[[], T_Result],
        hour: typing.Callable[[], T_Result],
        day: typing.Callable[[], T_Result],
        week: typing.Callable[[], T_Result],
        ten_day: typing.Callable[[], T_Result],
        half_month: typing.Callable[[], T_Result],
        month: typing.Callable[[], T_Result],
        quarter: typing.Callable[[], T_Result],
        half_year: typing.Callable[[], T_Result],
        year: typing.Callable[[], T_Result],
        decade: typing.Callable[[], T_Result],
        century: typing.Callable[[], T_Result],
        millennium: typing.Callable[[], T_Result],
        night: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeRecurrentUnit.NO_UNIT:
            return no_unit()
        if self is NlpSemanticParsingDatetimeRecurrentUnit.NANOSECOND:
            return nanosecond()
        if self is NlpSemanticParsingDatetimeRecurrentUnit.MICROSECOND:
            return microsecond()
        if self is NlpSemanticParsingDatetimeRecurrentUnit.MILLISECOND:
            return millisecond()
        if self is NlpSemanticParsingDatetimeRecurrentUnit.SECOND:
            return second()
        if self is NlpSemanticParsingDatetimeRecurrentUnit.MINUTE:
            return minute()
        if self is NlpSemanticParsingDatetimeRecurrentUnit.HOUR:
            return hour()
        if self is NlpSemanticParsingDatetimeRecurrentUnit.DAY:
            return day()
        if self is NlpSemanticParsingDatetimeRecurrentUnit.WEEK:
            return week()
        if self is NlpSemanticParsingDatetimeRecurrentUnit.TEN_DAY:
            return ten_day()
        if self is NlpSemanticParsingDatetimeRecurrentUnit.HALF_MONTH:
            return half_month()
        if self is NlpSemanticParsingDatetimeRecurrentUnit.MONTH:
            return month()
        if self is NlpSemanticParsingDatetimeRecurrentUnit.QUARTER:
            return quarter()
        if self is NlpSemanticParsingDatetimeRecurrentUnit.HALF_YEAR:
            return half_year()
        if self is NlpSemanticParsingDatetimeRecurrentUnit.YEAR:
            return year()
        if self is NlpSemanticParsingDatetimeRecurrentUnit.DECADE:
            return decade()
        if self is NlpSemanticParsingDatetimeRecurrentUnit.CENTURY:
            return century()
        if self is NlpSemanticParsingDatetimeRecurrentUnit.MILLENNIUM:
            return millennium()
        if self is NlpSemanticParsingDatetimeRecurrentUnit.NIGHT:
            return night()
