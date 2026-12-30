

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutOpenWorkspacesWorkspaceIdUsersUserIdUpdateRoleRequestRole(enum.StrEnum):
    """
    New role for the user.
    """

    ADMIN = "admin"
    USER = "user"
    READONLY = "readonly"

    def visit(
        self,
        admin: typing.Callable[[], T_Result],
        user: typing.Callable[[], T_Result],
        readonly: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PutOpenWorkspacesWorkspaceIdUsersUserIdUpdateRoleRequestRole.ADMIN:
            return admin()
        if self is PutOpenWorkspacesWorkspaceIdUsersUserIdUpdateRoleRequestRole.USER:
            return user()
        if self is PutOpenWorkspacesWorkspaceIdUsersUserIdUpdateRoleRequestRole.READONLY:
            return readonly()
