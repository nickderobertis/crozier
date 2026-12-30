

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SyncChangeOp(enum.StrEnum):
    UPSERT = "upsert"
    DELETE = "delete"

    def visit(self, upsert: typing.Callable[[], T_Result], delete: typing.Callable[[], T_Result]) -> T_Result:
        if self is SyncChangeOp.UPSERT:
            return upsert()
        if self is SyncChangeOp.DELETE:
            return delete()
