

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeTargetToFetchWeekdayItem(enum.StrEnum):
    NO_DAY_OF_WEEK = "NO_DAY_OF_WEEK"
    SUNDAY = "SUNDAY"
    MONDAY = "MONDAY"
    TUESDAY = "TUESDAY"
    WEDNESDAY = "WEDNESDAY"
    THURSDAY = "THURSDAY"
    FRIDAY = "FRIDAY"
    SATURDAY = "SATURDAY"
    WEEKEND = "WEEKEND"

    def visit(
        self,
        no_day_of_week: typing.Callable[[], T_Result],
        sunday: typing.Callable[[], T_Result],
        monday: typing.Callable[[], T_Result],
        tuesday: typing.Callable[[], T_Result],
        wednesday: typing.Callable[[], T_Result],
        thursday: typing.Callable[[], T_Result],
        friday: typing.Callable[[], T_Result],
        saturday: typing.Callable[[], T_Result],
        weekend: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeTargetToFetchWeekdayItem.NO_DAY_OF_WEEK:
            return no_day_of_week()
        if self is NlpSemanticParsingDatetimeTargetToFetchWeekdayItem.SUNDAY:
            return sunday()
        if self is NlpSemanticParsingDatetimeTargetToFetchWeekdayItem.MONDAY:
            return monday()
        if self is NlpSemanticParsingDatetimeTargetToFetchWeekdayItem.TUESDAY:
            return tuesday()
        if self is NlpSemanticParsingDatetimeTargetToFetchWeekdayItem.WEDNESDAY:
            return wednesday()
        if self is NlpSemanticParsingDatetimeTargetToFetchWeekdayItem.THURSDAY:
            return thursday()
        if self is NlpSemanticParsingDatetimeTargetToFetchWeekdayItem.FRIDAY:
            return friday()
        if self is NlpSemanticParsingDatetimeTargetToFetchWeekdayItem.SATURDAY:
            return saturday()
        if self is NlpSemanticParsingDatetimeTargetToFetchWeekdayItem.WEEKEND:
            return weekend()
