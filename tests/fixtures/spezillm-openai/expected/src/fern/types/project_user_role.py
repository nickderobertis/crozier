

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProjectUserRole(enum.StrEnum):
    """
    `owner` or `member`
    """

    OWNER = "owner"
    MEMBER = "member"

    def visit(self, owner: typing.Callable[[], T_Result], member: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProjectUserRole.OWNER:
            return owner()
        if self is ProjectUserRole.MEMBER:
            return member()
