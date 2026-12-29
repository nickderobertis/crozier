

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WorkspacePermissionsItem(enum.StrEnum):
    READ = "read"
    CREATE = "create"
    UPDATE = "update"
    MOVE = "move"
    DELETE = "delete"
    SEARCH = "search"

    def visit(
        self,
        read: typing.Callable[[], T_Result],
        create: typing.Callable[[], T_Result],
        update: typing.Callable[[], T_Result],
        move: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
        search: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WorkspacePermissionsItem.READ:
            return read()
        if self is WorkspacePermissionsItem.CREATE:
            return create()
        if self is WorkspacePermissionsItem.UPDATE:
            return update()
        if self is WorkspacePermissionsItem.MOVE:
            return move()
        if self is WorkspacePermissionsItem.DELETE:
            return delete()
        if self is WorkspacePermissionsItem.SEARCH:
            return search()
