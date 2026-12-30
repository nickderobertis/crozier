

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UsageByMemberItemRole(enum.StrEnum):
    ADMIN = "admin"
    MEMBER = "member"

    def visit(self, admin: typing.Callable[[], T_Result], member: typing.Callable[[], T_Result]) -> T_Result:
        if self is UsageByMemberItemRole.ADMIN:
            return admin()
        if self is UsageByMemberItemRole.MEMBER:
            return member()
