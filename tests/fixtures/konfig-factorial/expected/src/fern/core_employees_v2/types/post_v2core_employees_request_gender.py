

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostV2CoreEmployeesRequestGender(enum.StrEnum):
    MALE = "male"
    FEMALE = "female"

    def visit(self, male: typing.Callable[[], T_Result], female: typing.Callable[[], T_Result]) -> T_Result:
        if self is PostV2CoreEmployeesRequestGender.MALE:
            return male()
        if self is PostV2CoreEmployeesRequestGender.FEMALE:
            return female()
