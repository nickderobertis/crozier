

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CurrentUserCalendarSettingsFirstDayOfWeek(enum.StrEnum):
    AUTO = "auto"
    SUNDAY = "sunday"
    MONDAY = "monday"
    SATURDAY = "saturday"

    def visit(
        self,
        auto: typing.Callable[[], T_Result],
        sunday: typing.Callable[[], T_Result],
        monday: typing.Callable[[], T_Result],
        saturday: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CurrentUserCalendarSettingsFirstDayOfWeek.AUTO:
            return auto()
        if self is CurrentUserCalendarSettingsFirstDayOfWeek.SUNDAY:
            return sunday()
        if self is CurrentUserCalendarSettingsFirstDayOfWeek.MONDAY:
            return monday()
        if self is CurrentUserCalendarSettingsFirstDayOfWeek.SATURDAY:
            return saturday()
