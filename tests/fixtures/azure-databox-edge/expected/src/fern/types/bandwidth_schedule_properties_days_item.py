

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BandwidthSchedulePropertiesDaysItem(enum.StrEnum):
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
        if self is BandwidthSchedulePropertiesDaysItem.SUNDAY:
            return sunday()
        if self is BandwidthSchedulePropertiesDaysItem.MONDAY:
            return monday()
        if self is BandwidthSchedulePropertiesDaysItem.TUESDAY:
            return tuesday()
        if self is BandwidthSchedulePropertiesDaysItem.WEDNESDAY:
            return wednesday()
        if self is BandwidthSchedulePropertiesDaysItem.THURSDAY:
            return thursday()
        if self is BandwidthSchedulePropertiesDaysItem.FRIDAY:
            return friday()
        if self is BandwidthSchedulePropertiesDaysItem.SATURDAY:
            return saturday()
