

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SyncEventMessageRemovedType(enum.StrEnum):
    SYNC = "sync"

    def visit(self, sync: typing.Callable[[], T_Result]) -> T_Result:
        if self is SyncEventMessageRemovedType.SYNC:
            return sync()
