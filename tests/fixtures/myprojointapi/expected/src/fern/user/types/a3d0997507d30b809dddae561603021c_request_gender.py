

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class A3D0997507D30B809Dddae561603021CRequestGender(enum.StrEnum):
    MALE = "male"
    FEMALE = "female"

    def visit(self, male: typing.Callable[[], T_Result], female: typing.Callable[[], T_Result]) -> T_Result:
        if self is A3D0997507D30B809Dddae561603021CRequestGender.MALE:
            return male()
        if self is A3D0997507D30B809Dddae561603021CRequestGender.FEMALE:
            return female()
