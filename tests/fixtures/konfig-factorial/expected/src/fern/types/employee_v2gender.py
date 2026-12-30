

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EmployeeV2Gender(enum.StrEnum):
    MALE = "male"
    FEMALE = "female"

    def visit(self, male: typing.Callable[[], T_Result], female: typing.Callable[[], T_Result]) -> T_Result:
        if self is EmployeeV2Gender.MALE:
            return male()
        if self is EmployeeV2Gender.FEMALE:
            return female()
