

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EmployeeHiringBaseCompensationType(enum.StrEnum):
    YEARLY = "yearly"
    MONTHLY = "monthly"
    WEEKLY = "weekly"
    HOURLY = "hourly"

    def visit(
        self,
        yearly: typing.Callable[[], T_Result],
        monthly: typing.Callable[[], T_Result],
        weekly: typing.Callable[[], T_Result],
        hourly: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EmployeeHiringBaseCompensationType.YEARLY:
            return yearly()
        if self is EmployeeHiringBaseCompensationType.MONTHLY:
            return monthly()
        if self is EmployeeHiringBaseCompensationType.WEEKLY:
            return weekly()
        if self is EmployeeHiringBaseCompensationType.HOURLY:
            return hourly()
