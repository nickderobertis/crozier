

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MemberUpdateRequestRole(enum.StrEnum):
    ADMIN = "admin"
    MEMBER = "member"

    def visit(self, admin: typing.Callable[[], T_Result], member: typing.Callable[[], T_Result]) -> T_Result:
        if self is MemberUpdateRequestRole.ADMIN:
            return admin()
        if self is MemberUpdateRequestRole.MEMBER:
            return member()
