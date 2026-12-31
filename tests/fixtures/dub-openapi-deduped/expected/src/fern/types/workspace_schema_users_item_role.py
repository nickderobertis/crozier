

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WorkspaceSchemaUsersItemRole(enum.StrEnum):
    """
    The role of the authenticated user in the workspace.
    """

    OWNER = "owner"
    MEMBER = "member"

    def visit(self, owner: typing.Callable[[], T_Result], member: typing.Callable[[], T_Result]) -> T_Result:
        if self is WorkspaceSchemaUsersItemRole.OWNER:
            return owner()
        if self is WorkspaceSchemaUsersItemRole.MEMBER:
            return member()
