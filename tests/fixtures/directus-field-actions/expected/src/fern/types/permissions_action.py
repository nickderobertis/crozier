

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PermissionsAction(enum.StrEnum):
    """
    What action this permission applies to.
    """

    CREATE = "create"
    READ = "read"
    UPDATE = "update"
    DELETE = "delete"

    def visit(
        self,
        create: typing.Callable[[], T_Result],
        read: typing.Callable[[], T_Result],
        update: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PermissionsAction.CREATE:
            return create()
        if self is PermissionsAction.READ:
            return read()
        if self is PermissionsAction.UPDATE:
            return update()
        if self is PermissionsAction.DELETE:
            return delete()
