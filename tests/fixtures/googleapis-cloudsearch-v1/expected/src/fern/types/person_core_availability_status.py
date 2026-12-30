

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PersonCoreAvailabilityStatus(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    OUT_OF_OFFICE = "OUT_OF_OFFICE"
    OUTSIDE_WORKING_HOURS = "OUTSIDE_WORKING_HOURS"
    AVAILABLE = "AVAILABLE"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        out_of_office: typing.Callable[[], T_Result],
        outside_working_hours: typing.Callable[[], T_Result],
        available: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PersonCoreAvailabilityStatus.UNKNOWN:
            return unknown()
        if self is PersonCoreAvailabilityStatus.OUT_OF_OFFICE:
            return out_of_office()
        if self is PersonCoreAvailabilityStatus.OUTSIDE_WORKING_HOURS:
            return outside_working_hours()
        if self is PersonCoreAvailabilityStatus.AVAILABLE:
            return available()
