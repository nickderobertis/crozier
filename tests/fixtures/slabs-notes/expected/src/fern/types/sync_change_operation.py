

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SyncChangeOperation(enum.StrEnum):
    CREATE = "create"
    UPDATE = "update"
    DELETE = "delete"

    def visit(
        self,
        create: typing.Callable[[], T_Result],
        update: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SyncChangeOperation.CREATE:
            return create()
        if self is SyncChangeOperation.UPDATE:
            return update()
        if self is SyncChangeOperation.DELETE:
            return delete()
