

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BlueprintResourceImpactOnInstallItem(enum.StrEnum):
    CREATE = "create"
    UPDATE = "update"
    INTERNAL_UPDATE = "internal-update"
    NO_OP = "no-op"
    DELETE = "delete"
    IGNORED = "ignored"
    ERROR = "error"

    def visit(
        self,
        create: typing.Callable[[], T_Result],
        update: typing.Callable[[], T_Result],
        internal_update: typing.Callable[[], T_Result],
        no_op: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
        ignored: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BlueprintResourceImpactOnInstallItem.CREATE:
            return create()
        if self is BlueprintResourceImpactOnInstallItem.UPDATE:
            return update()
        if self is BlueprintResourceImpactOnInstallItem.INTERNAL_UPDATE:
            return internal_update()
        if self is BlueprintResourceImpactOnInstallItem.NO_OP:
            return no_op()
        if self is BlueprintResourceImpactOnInstallItem.DELETE:
            return delete()
        if self is BlueprintResourceImpactOnInstallItem.IGNORED:
            return ignored()
        if self is BlueprintResourceImpactOnInstallItem.ERROR:
            return error()
