

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsRecurrenceWeeklyPatternWeeklyPatternEnd(enum.StrEnum):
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
        if self is NlpSemanticParsingModelsRecurrenceWeeklyPatternWeeklyPatternEnd.MONDAY:
            return monday()
        if self is NlpSemanticParsingModelsRecurrenceWeeklyPatternWeeklyPatternEnd.TUESDAY:
            return tuesday()
        if self is NlpSemanticParsingModelsRecurrenceWeeklyPatternWeeklyPatternEnd.WEDNESDAY:
            return wednesday()
        if self is NlpSemanticParsingModelsRecurrenceWeeklyPatternWeeklyPatternEnd.THURSDAY:
            return thursday()
        if self is NlpSemanticParsingModelsRecurrenceWeeklyPatternWeeklyPatternEnd.FRIDAY:
            return friday()
        if self is NlpSemanticParsingModelsRecurrenceWeeklyPatternWeeklyPatternEnd.SATURDAY:
            return saturday()
        if self is NlpSemanticParsingModelsRecurrenceWeeklyPatternWeeklyPatternEnd.SUNDAY:
            return sunday()
