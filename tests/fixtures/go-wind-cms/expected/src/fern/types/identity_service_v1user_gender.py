

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IdentityServiceV1UserGender(enum.StrEnum):
    """
    性别
    """

    SECRET = "SECRET"
    MALE = "MALE"
    FEMALE = "FEMALE"

    def visit(
        self,
        secret: typing.Callable[[], T_Result],
        male: typing.Callable[[], T_Result],
        female: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IdentityServiceV1UserGender.SECRET:
            return secret()
        if self is IdentityServiceV1UserGender.MALE:
            return male()
        if self is IdentityServiceV1UserGender.FEMALE:
            return female()
