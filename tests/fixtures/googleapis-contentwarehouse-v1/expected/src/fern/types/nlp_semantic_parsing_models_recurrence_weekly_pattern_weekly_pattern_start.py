

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsRecurrenceWeeklyPatternWeeklyPatternStart(enum.StrEnum):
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
        if self is NlpSemanticParsingModelsRecurrenceWeeklyPatternWeeklyPatternStart.MONDAY:
            return monday()
        if self is NlpSemanticParsingModelsRecurrenceWeeklyPatternWeeklyPatternStart.TUESDAY:
            return tuesday()
        if self is NlpSemanticParsingModelsRecurrenceWeeklyPatternWeeklyPatternStart.WEDNESDAY:
            return wednesday()
        if self is NlpSemanticParsingModelsRecurrenceWeeklyPatternWeeklyPatternStart.THURSDAY:
            return thursday()
        if self is NlpSemanticParsingModelsRecurrenceWeeklyPatternWeeklyPatternStart.FRIDAY:
            return friday()
        if self is NlpSemanticParsingModelsRecurrenceWeeklyPatternWeeklyPatternStart.SATURDAY:
            return saturday()
        if self is NlpSemanticParsingModelsRecurrenceWeeklyPatternWeeklyPatternStart.SUNDAY:
            return sunday()
