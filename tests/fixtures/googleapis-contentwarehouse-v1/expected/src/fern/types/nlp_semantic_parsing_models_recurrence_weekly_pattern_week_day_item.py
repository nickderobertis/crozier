

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsRecurrenceWeeklyPatternWeekDayItem(enum.StrEnum):
    MONDAY = "MONDAY"
    TUESDAY = "TUESDAY"
    WEDNESDAY = "WEDNESDAY"
    THURSDAY = "THURSDAY"
    FRIDAY = "FRIDAY"
    SATURDAY = "SATURDAY"
    SUNDAY = "SUNDAY"

    def visit(
        self,
        monday: typing.Callable[[], T_Result],
        tuesday: typing.Callable[[], T_Result],
        wednesday: typing.Callable[[], T_Result],
        thursday: typing.Callable[[], T_Result],
        friday: typing.Callable[[], T_Result],
        saturday: typing.Callable[[], T_Result],
        sunday: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsRecurrenceWeeklyPatternWeekDayItem.MONDAY:
            return monday()
        if self is NlpSemanticParsingModelsRecurrenceWeeklyPatternWeekDayItem.TUESDAY:
            return tuesday()
        if self is NlpSemanticParsingModelsRecurrenceWeeklyPatternWeekDayItem.WEDNESDAY:
            return wednesday()
        if self is NlpSemanticParsingModelsRecurrenceWeeklyPatternWeekDayItem.THURSDAY:
            return thursday()
        if self is NlpSemanticParsingModelsRecurrenceWeeklyPatternWeekDayItem.FRIDAY:
            return friday()
        if self is NlpSemanticParsingModelsRecurrenceWeeklyPatternWeekDayItem.SATURDAY:
            return saturday()
        if self is NlpSemanticParsingModelsRecurrenceWeeklyPatternWeekDayItem.SUNDAY:
            return sunday()
