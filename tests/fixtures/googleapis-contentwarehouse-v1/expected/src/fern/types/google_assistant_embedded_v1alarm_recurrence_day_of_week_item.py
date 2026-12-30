

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleAssistantEmbeddedV1AlarmRecurrenceDayOfWeekItem(enum.StrEnum):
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
        if self is GoogleAssistantEmbeddedV1AlarmRecurrenceDayOfWeekItem.DAY_OF_WEEK_UNSPECIFIED:
            return day_of_week_unspecified()
        if self is GoogleAssistantEmbeddedV1AlarmRecurrenceDayOfWeekItem.MONDAY:
            return monday()
        if self is GoogleAssistantEmbeddedV1AlarmRecurrenceDayOfWeekItem.TUESDAY:
            return tuesday()
        if self is GoogleAssistantEmbeddedV1AlarmRecurrenceDayOfWeekItem.WEDNESDAY:
            return wednesday()
        if self is GoogleAssistantEmbeddedV1AlarmRecurrenceDayOfWeekItem.THURSDAY:
            return thursday()
        if self is GoogleAssistantEmbeddedV1AlarmRecurrenceDayOfWeekItem.FRIDAY:
            return friday()
        if self is GoogleAssistantEmbeddedV1AlarmRecurrenceDayOfWeekItem.SATURDAY:
            return saturday()
        if self is GoogleAssistantEmbeddedV1AlarmRecurrenceDayOfWeekItem.SUNDAY:
            return sunday()
