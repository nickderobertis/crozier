

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CurrentUserCalendarSettingsPatchRequestFirstDayOfWeek(enum.StrEnum):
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
        if self is CurrentUserCalendarSettingsPatchRequestFirstDayOfWeek.AUTO:
            return auto()
        if self is CurrentUserCalendarSettingsPatchRequestFirstDayOfWeek.SUNDAY:
            return sunday()
        if self is CurrentUserCalendarSettingsPatchRequestFirstDayOfWeek.MONDAY:
            return monday()
        if self is CurrentUserCalendarSettingsPatchRequestFirstDayOfWeek.SATURDAY:
            return saturday()
