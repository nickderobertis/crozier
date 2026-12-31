

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthStatusRole(enum.StrEnum):
    ANONYMOUS = "anonymous"
    VIEWER = "viewer"
    USER = "user"
    ADMIN = "admin"

    def visit(
        self,
        anonymous: typing.Callable[[], T_Result],
        viewer: typing.Callable[[], T_Result],
        user: typing.Callable[[], T_Result],
        admin: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AuthStatusRole.ANONYMOUS:
            return anonymous()
        if self is AuthStatusRole.VIEWER:
            return viewer()
        if self is AuthStatusRole.USER:
            return user()
        if self is AuthStatusRole.ADMIN:
            return admin()
