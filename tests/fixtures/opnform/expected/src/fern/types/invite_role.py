

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InviteRole(enum.StrEnum):
    ADMIN = "admin"
    USER = "user"
    READONLY = "readonly"

    def visit(
        self,
        admin: typing.Callable[[], T_Result],
        user: typing.Callable[[], T_Result],
        readonly: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InviteRole.ADMIN:
            return admin()
        if self is InviteRole.USER:
            return user()
        if self is InviteRole.READONLY:
            return readonly()
