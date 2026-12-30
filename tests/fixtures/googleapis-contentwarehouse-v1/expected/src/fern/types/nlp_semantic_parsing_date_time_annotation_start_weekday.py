

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDateTimeAnnotationStartWeekday(enum.StrEnum):
    UNKNOWN_DAY = "UNKNOWN_DAY"
    SUNDAY = "SUNDAY"
    MONDAY = "MONDAY"
    TUESDAY = "TUESDAY"
    WEDNESDAY = "WEDNESDAY"
    THURSDAY = "THURSDAY"
    FRIDAY = "FRIDAY"
    SATURDAY = "SATURDAY"

    def visit(
        self,
        unknown_day: typing.Callable[[], T_Result],
        sunday: typing.Callable[[], T_Result],
        monday: typing.Callable[[], T_Result],
        tuesday: typing.Callable[[], T_Result],
        wednesday: typing.Callable[[], T_Result],
        thursday: typing.Callable[[], T_Result],
        friday: typing.Callable[[], T_Result],
        saturday: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDateTimeAnnotationStartWeekday.UNKNOWN_DAY:
            return unknown_day()
        if self is NlpSemanticParsingDateTimeAnnotationStartWeekday.SUNDAY:
            return sunday()
        if self is NlpSemanticParsingDateTimeAnnotationStartWeekday.MONDAY:
            return monday()
        if self is NlpSemanticParsingDateTimeAnnotationStartWeekday.TUESDAY:
            return tuesday()
        if self is NlpSemanticParsingDateTimeAnnotationStartWeekday.WEDNESDAY:
            return wednesday()
        if self is NlpSemanticParsingDateTimeAnnotationStartWeekday.THURSDAY:
            return thursday()
        if self is NlpSemanticParsingDateTimeAnnotationStartWeekday.FRIDAY:
            return friday()
        if self is NlpSemanticParsingDateTimeAnnotationStartWeekday.SATURDAY:
            return saturday()
