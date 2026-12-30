

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ViewerRole(enum.StrEnum):
    ADMIN = "admin"
    MEMBER = "member"

    def visit(self, admin: typing.Callable[[], T_Result], member: typing.Callable[[], T_Result]) -> T_Result:
        if self is ViewerRole.ADMIN:
            return admin()
        if self is ViewerRole.MEMBER:
            return member()
