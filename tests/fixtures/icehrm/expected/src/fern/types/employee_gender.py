

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EmployeeGender(enum.StrEnum):
    MALE = "Male"
    FEMALE = "Female"
    OTHER = "Other"

    def visit(
        self,
        male: typing.Callable[[], T_Result],
        female: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EmployeeGender.MALE:
            return male()
        if self is EmployeeGender.FEMALE:
            return female()
        if self is EmployeeGender.OTHER:
            return other()
