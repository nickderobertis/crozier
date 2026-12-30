

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeTargetToFetchMonth(enum.StrEnum):
    NO_MONTH = "NO_MONTH"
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
        no_month: typing.Callable[[], T_Result],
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
        if self is NlpSemanticParsingDatetimeTargetToFetchMonth.NO_MONTH:
            return no_month()
        if self is NlpSemanticParsingDatetimeTargetToFetchMonth.JANUARY:
            return january()
        if self is NlpSemanticParsingDatetimeTargetToFetchMonth.FEBRUARY:
            return february()
        if self is NlpSemanticParsingDatetimeTargetToFetchMonth.MARCH:
            return march()
        if self is NlpSemanticParsingDatetimeTargetToFetchMonth.APRIL:
            return april()
        if self is NlpSemanticParsingDatetimeTargetToFetchMonth.MAY:
            return may()
        if self is NlpSemanticParsingDatetimeTargetToFetchMonth.JUNE:
            return june()
        if self is NlpSemanticParsingDatetimeTargetToFetchMonth.JULY:
            return july()
        if self is NlpSemanticParsingDatetimeTargetToFetchMonth.AUGUST:
            return august()
        if self is NlpSemanticParsingDatetimeTargetToFetchMonth.SEPTEMBER:
            return september()
        if self is NlpSemanticParsingDatetimeTargetToFetchMonth.OCTOBER:
            return october()
        if self is NlpSemanticParsingDatetimeTargetToFetchMonth.NOVEMBER:
            return november()
        if self is NlpSemanticParsingDatetimeTargetToFetchMonth.DECEMBER:
            return december()
