

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class NineHundredThreeF2E0Df1A8857Bee538Fc055417F0RequestGender(enum.StrEnum):
    MALE = "male"
    FEMALE = "female"

    def visit(self, male: typing.Callable[[], T_Result], female: typing.Callable[[], T_Result]) -> T_Result:
        if self is NineHundredThreeF2E0Df1A8857Bee538Fc055417F0RequestGender.MALE:
            return male()
        if self is NineHundredThreeF2E0Df1A8857Bee538Fc055417F0RequestGender.FEMALE:
            return female()
