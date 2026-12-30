

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsRecurrenceYearlyPatternYearMonthItem(enum.StrEnum):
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
        if self is NlpSemanticParsingModelsRecurrenceYearlyPatternYearMonthItem.JANUARY:
            return january()
        if self is NlpSemanticParsingModelsRecurrenceYearlyPatternYearMonthItem.FEBRUARY:
            return february()
        if self is NlpSemanticParsingModelsRecurrenceYearlyPatternYearMonthItem.MARCH:
            return march()
        if self is NlpSemanticParsingModelsRecurrenceYearlyPatternYearMonthItem.APRIL:
            return april()
        if self is NlpSemanticParsingModelsRecurrenceYearlyPatternYearMonthItem.MAY:
            return may()
        if self is NlpSemanticParsingModelsRecurrenceYearlyPatternYearMonthItem.JUNE:
            return june()
        if self is NlpSemanticParsingModelsRecurrenceYearlyPatternYearMonthItem.JULY:
            return july()
        if self is NlpSemanticParsingModelsRecurrenceYearlyPatternYearMonthItem.AUGUST:
            return august()
        if self is NlpSemanticParsingModelsRecurrenceYearlyPatternYearMonthItem.SEPTEMBER:
            return september()
        if self is NlpSemanticParsingModelsRecurrenceYearlyPatternYearMonthItem.OCTOBER:
            return october()
        if self is NlpSemanticParsingModelsRecurrenceYearlyPatternYearMonthItem.NOVEMBER:
            return november()
        if self is NlpSemanticParsingModelsRecurrenceYearlyPatternYearMonthItem.DECEMBER:
            return december()
