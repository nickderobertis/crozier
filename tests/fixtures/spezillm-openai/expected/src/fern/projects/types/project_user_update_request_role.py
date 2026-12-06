

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ProjectUserUpdateRequestRole(enum.StrEnum):
    """
    `owner` or `member`
    """

    OWNER = "owner"
    MEMBER = "member"

    def visit(self, owner: typing.Callable[[], T_Result], member: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProjectUserUpdateRequestRole.OWNER:
            return owner()
        if self is ProjectUserUpdateRequestRole.MEMBER:
            return member()
