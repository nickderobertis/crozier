

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Days(enum.StrEnum):
    """
    A string enum representing days of the week
    """

    SUNDAY = "Sunday"
    MONDAY = "Monday"
    TUESDAY = "Tuesday"
    WEDNESDAY = "Wednesday"
    THURSDAY = "Thursday"
    FRIDAY = "Friday"
    SATURDAY = "Saturday"

    def visit(
        self,
        sunday: typing.Callable[[], T_Result],
        monday: typing.Callable[[], T_Result],
        tuesday: typing.Callable[[], T_Result],
        wednesday: typing.Callable[[], T_Result],
        thursday: typing.Callable[[], T_Result],
        friday: typing.Callable[[], T_Result],
        saturday: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Days.SUNDAY:
            return sunday()
        if self is Days.MONDAY:
            return monday()
        if self is Days.TUESDAY:
            return tuesday()
        if self is Days.WEDNESDAY:
            return wednesday()
        if self is Days.THURSDAY:
            return thursday()
        if self is Days.FRIDAY:
            return friday()
        if self is Days.SATURDAY:
            return saturday()
