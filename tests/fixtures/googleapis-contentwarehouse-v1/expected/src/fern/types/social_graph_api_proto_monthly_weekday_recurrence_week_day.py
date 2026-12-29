

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphApiProtoMonthlyWeekdayRecurrenceWeekDay(enum.StrEnum):
    """
    The nth occurrence of week_day to match. I.e. For 3rd Wednesday of the month, week_day = WEDNESDAY and week_day_number = 3. Values beyond the end of the month are skipped.
    """

    DAY_OF_WEEK_UNSPECIFIED = "DAY_OF_WEEK_UNSPECIFIED"
    MONDAY = "MONDAY"
    TUESDAY = "TUESDAY"
    WEDNESDAY = "WEDNESDAY"
    THURSDAY = "THURSDAY"
    FRIDAY = "FRIDAY"
    SATURDAY = "SATURDAY"
    SUNDAY = "SUNDAY"

    def visit(
        self,
        day_of_week_unspecified: typing.Callable[[], T_Result],
        monday: typing.Callable[[], T_Result],
        tuesday: typing.Callable[[], T_Result],
        wednesday: typing.Callable[[], T_Result],
        thursday: typing.Callable[[], T_Result],
        friday: typing.Callable[[], T_Result],
        saturday: typing.Callable[[], T_Result],
        sunday: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialGraphApiProtoMonthlyWeekdayRecurrenceWeekDay.DAY_OF_WEEK_UNSPECIFIED:
            return day_of_week_unspecified()
        if self is SocialGraphApiProtoMonthlyWeekdayRecurrenceWeekDay.MONDAY:
            return monday()
        if self is SocialGraphApiProtoMonthlyWeekdayRecurrenceWeekDay.TUESDAY:
            return tuesday()
        if self is SocialGraphApiProtoMonthlyWeekdayRecurrenceWeekDay.WEDNESDAY:
            return wednesday()
        if self is SocialGraphApiProtoMonthlyWeekdayRecurrenceWeekDay.THURSDAY:
            return thursday()
        if self is SocialGraphApiProtoMonthlyWeekdayRecurrenceWeekDay.FRIDAY:
            return friday()
        if self is SocialGraphApiProtoMonthlyWeekdayRecurrenceWeekDay.SATURDAY:
            return saturday()
        if self is SocialGraphApiProtoMonthlyWeekdayRecurrenceWeekDay.SUNDAY:
            return sunday()
