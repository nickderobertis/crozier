

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RoleEnum(enum.StrEnum):
    """
    * `ADMIN` - Admin
    * `USER` - User
    """

    ADMIN = "ADMIN"
    USER = "USER"

    def visit(self, admin: typing.Callable[[], T_Result], user: typing.Callable[[], T_Result]) -> T_Result:
        if self is RoleEnum.ADMIN:
            return admin()
        if self is RoleEnum.USER:
            return user()
