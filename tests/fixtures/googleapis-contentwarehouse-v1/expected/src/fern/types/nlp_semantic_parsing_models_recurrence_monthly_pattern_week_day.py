

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsRecurrenceMonthlyPatternWeekDay(enum.StrEnum):
    """
    For capturing the nth weekday of the month. Use together with week_day_number or last_week to specify n.
    """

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
        if self is NlpSemanticParsingModelsRecurrenceMonthlyPatternWeekDay.MONDAY:
            return monday()
        if self is NlpSemanticParsingModelsRecurrenceMonthlyPatternWeekDay.TUESDAY:
            return tuesday()
        if self is NlpSemanticParsingModelsRecurrenceMonthlyPatternWeekDay.WEDNESDAY:
            return wednesday()
        if self is NlpSemanticParsingModelsRecurrenceMonthlyPatternWeekDay.THURSDAY:
            return thursday()
        if self is NlpSemanticParsingModelsRecurrenceMonthlyPatternWeekDay.FRIDAY:
            return friday()
        if self is NlpSemanticParsingModelsRecurrenceMonthlyPatternWeekDay.SATURDAY:
            return saturday()
        if self is NlpSemanticParsingModelsRecurrenceMonthlyPatternWeekDay.SUNDAY:
            return sunday()
