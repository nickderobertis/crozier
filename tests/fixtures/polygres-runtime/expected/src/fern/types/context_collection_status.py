

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextCollectionStatus(enum.StrEnum):
    READY = "ready"
    STALE = "stale"
    FAILED = "failed"
    DELETING = "deleting"

    def visit(
        self,
        ready: typing.Callable[[], T_Result],
        stale: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        deleting: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContextCollectionStatus.READY:
            return ready()
        if self is ContextCollectionStatus.STALE:
            return stale()
        if self is ContextCollectionStatus.FAILED:
            return failed()
        if self is ContextCollectionStatus.DELETING:
            return deleting()
