

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProjectServiceAccountRole(enum.StrEnum):
    """
    `owner` or `member`
    """

    OWNER = "owner"
    MEMBER = "member"

    def visit(self, owner: typing.Callable[[], T_Result], member: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProjectServiceAccountRole.OWNER:
            return owner()
        if self is ProjectServiceAccountRole.MEMBER:
            return member()
