

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MemberItemRole(enum.StrEnum):
    ADMIN = "admin"
    MEMBER = "member"

    def visit(self, admin: typing.Callable[[], T_Result], member: typing.Callable[[], T_Result]) -> T_Result:
        if self is MemberItemRole.ADMIN:
            return admin()
        if self is MemberItemRole.MEMBER:
            return member()
