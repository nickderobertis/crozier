

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserRole(enum.StrEnum):
    GUEST = "guest"
    AUTHORIZED = "authorized"
    ADMIN = "admin"
    BANNED = "banned"

    def visit(
        self,
        guest: typing.Callable[[], T_Result],
        authorized: typing.Callable[[], T_Result],
        admin: typing.Callable[[], T_Result],
        banned: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UserRole.GUEST:
            return guest()
        if self is UserRole.AUTHORIZED:
            return authorized()
        if self is UserRole.ADMIN:
            return admin()
        if self is UserRole.BANNED:
            return banned()
