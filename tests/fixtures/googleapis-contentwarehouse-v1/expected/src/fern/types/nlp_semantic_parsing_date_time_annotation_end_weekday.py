

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDateTimeAnnotationEndWeekday(enum.StrEnum):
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
        if self is NlpSemanticParsingDateTimeAnnotationEndWeekday.UNKNOWN_DAY:
            return unknown_day()
        if self is NlpSemanticParsingDateTimeAnnotationEndWeekday.SUNDAY:
            return sunday()
        if self is NlpSemanticParsingDateTimeAnnotationEndWeekday.MONDAY:
            return monday()
        if self is NlpSemanticParsingDateTimeAnnotationEndWeekday.TUESDAY:
            return tuesday()
        if self is NlpSemanticParsingDateTimeAnnotationEndWeekday.WEDNESDAY:
            return wednesday()
        if self is NlpSemanticParsingDateTimeAnnotationEndWeekday.THURSDAY:
            return thursday()
        if self is NlpSemanticParsingDateTimeAnnotationEndWeekday.FRIDAY:
            return friday()
        if self is NlpSemanticParsingDateTimeAnnotationEndWeekday.SATURDAY:
            return saturday()
