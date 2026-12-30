

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsDowntimePeriodStartDay(enum.StrEnum):
    """
    The day of the week when this downtime period starts. Required.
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
        if self is AssistantApiSettingsDowntimePeriodStartDay.DAY_OF_WEEK_UNSPECIFIED:
            return day_of_week_unspecified()
        if self is AssistantApiSettingsDowntimePeriodStartDay.MONDAY:
            return monday()
        if self is AssistantApiSettingsDowntimePeriodStartDay.TUESDAY:
            return tuesday()
        if self is AssistantApiSettingsDowntimePeriodStartDay.WEDNESDAY:
            return wednesday()
        if self is AssistantApiSettingsDowntimePeriodStartDay.THURSDAY:
            return thursday()
        if self is AssistantApiSettingsDowntimePeriodStartDay.FRIDAY:
            return friday()
        if self is AssistantApiSettingsDowntimePeriodStartDay.SATURDAY:
            return saturday()
        if self is AssistantApiSettingsDowntimePeriodStartDay.SUNDAY:
            return sunday()
