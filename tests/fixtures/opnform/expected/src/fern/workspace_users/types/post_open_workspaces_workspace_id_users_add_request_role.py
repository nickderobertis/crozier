

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostOpenWorkspacesWorkspaceIdUsersAddRequestRole(enum.StrEnum):
    ADMIN = "admin"
    USER = "user"
    READONLY = "readonly"

    def visit(
        self,
        admin: typing.Callable[[], T_Result],
        user: typing.Callable[[], T_Result],
        readonly: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostOpenWorkspacesWorkspaceIdUsersAddRequestRole.ADMIN:
            return admin()
        if self is PostOpenWorkspacesWorkspaceIdUsersAddRequestRole.USER:
            return user()
        if self is PostOpenWorkspacesWorkspaceIdUsersAddRequestRole.READONLY:
            return readonly()
