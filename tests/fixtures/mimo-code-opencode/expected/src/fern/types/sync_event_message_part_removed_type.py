

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SyncEventMessagePartRemovedType(enum.StrEnum):
    SYNC = "sync"

    def visit(self, sync: typing.Callable[[], T_Result]) -> T_Result:
        if self is SyncEventMessagePartRemovedType.SYNC:
            return sync()
