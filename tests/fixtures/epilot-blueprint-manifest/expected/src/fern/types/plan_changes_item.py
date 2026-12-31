

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PlanChangesItem(enum.StrEnum):
    CREATE = "create"
    UPDATE = "update"
    INTERNAL_UPDATE = "internal-update"
    NO_OP = "no-op"
    DELETE = "delete"
    IGNORED = "ignored"

    def visit(
        self,
        create: typing.Callable[[], T_Result],
        update: typing.Callable[[], T_Result],
        internal_update: typing.Callable[[], T_Result],
        no_op: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
        ignored: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PlanChangesItem.CREATE:
            return create()
        if self is PlanChangesItem.UPDATE:
            return update()
        if self is PlanChangesItem.INTERNAL_UPDATE:
            return internal_update()
        if self is PlanChangesItem.NO_OP:
            return no_op()
        if self is PlanChangesItem.DELETE:
            return delete()
        if self is PlanChangesItem.IGNORED:
            return ignored()
