

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserManagementModelUserManagementAction(enum.StrEnum):
    CREATE = "create"
    UPDATE = "update"
    DELETE = "delete"

    def visit(
        self,
        create: typing.Callable[[], T_Result],
        update: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UserManagementModelUserManagementAction.CREATE:
            return create()
        if self is UserManagementModelUserManagementAction.UPDATE:
            return update()
        if self is UserManagementModelUserManagementAction.DELETE:
            return delete()
