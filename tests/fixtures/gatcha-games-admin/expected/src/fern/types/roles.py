

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Roles(enum.StrEnum):
    """
    User's role in the system.
    """

    USER = "USER"
    ADMIN = "ADMIN"

    def visit(self, user: typing.Callable[[], T_Result], admin: typing.Callable[[], T_Result]) -> T_Result:
        if self is Roles.USER:
            return user()
        if self is Roles.ADMIN:
            return admin()
