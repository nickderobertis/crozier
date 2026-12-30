

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutV2CoreEmployeesIdRequestGender(enum.StrEnum):
    MALE = "male"
    FEMALE = "female"

    def visit(self, male: typing.Callable[[], T_Result], female: typing.Callable[[], T_Result]) -> T_Result:
        if self is PutV2CoreEmployeesIdRequestGender.MALE:
            return male()
        if self is PutV2CoreEmployeesIdRequestGender.FEMALE:
            return female()
