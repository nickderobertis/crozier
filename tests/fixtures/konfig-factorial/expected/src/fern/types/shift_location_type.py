

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ShiftLocationType(enum.StrEnum):
    OFFICE = "office"
    BUSINESS_TRIP = "business_trip"
    WORK_FROM_HOME = "work_from_home"

    def visit(
        self,
        office: typing.Callable[[], T_Result],
        business_trip: typing.Callable[[], T_Result],
        work_from_home: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ShiftLocationType.OFFICE:
            return office()
        if self is ShiftLocationType.BUSINESS_TRIP:
            return business_trip()
        if self is ShiftLocationType.WORK_FROM_HOME:
            return work_from_home()
