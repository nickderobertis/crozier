

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthStatusPermissionsItem(enum.StrEnum):
    WORKSPACE_READ = "workspace:read"
    WORKSPACE_WRITE = "workspace:write"
    ADMIN_MANAGE = "admin:manage"

    def visit(
        self,
        workspace_read: typing.Callable[[], T_Result],
        workspace_write: typing.Callable[[], T_Result],
        admin_manage: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AuthStatusPermissionsItem.WORKSPACE_READ:
            return workspace_read()
        if self is AuthStatusPermissionsItem.WORKSPACE_WRITE:
            return workspace_write()
        if self is AuthStatusPermissionsItem.ADMIN_MANAGE:
            return admin_manage()
