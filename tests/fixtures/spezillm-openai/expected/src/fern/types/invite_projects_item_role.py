

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InviteProjectsItemRole(enum.StrEnum):
    """
    Project membership role
    """

    MEMBER = "member"
    OWNER = "owner"

    def visit(self, member: typing.Callable[[], T_Result], owner: typing.Callable[[], T_Result]) -> T_Result:
        if self is InviteProjectsItemRole.MEMBER:
            return member()
        if self is InviteProjectsItemRole.OWNER:
            return owner()
