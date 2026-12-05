

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ProjectUserCreateRequestRole(enum.StrEnum):
    """
    `owner` or `member`
    """

    OWNER = "owner"
    MEMBER = "member"

    def visit(self, owner: typing.Callable[[], T_Result], member: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProjectUserCreateRequestRole.OWNER:
            return owner()
        if self is ProjectUserCreateRequestRole.MEMBER:
            return member()
