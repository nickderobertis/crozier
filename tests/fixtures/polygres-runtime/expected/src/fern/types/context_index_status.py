

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextIndexStatus(enum.StrEnum):
    MISSING = "missing"
    CREATING = "creating"
    READY = "ready"
    STALE = "stale"
    FAILED = "failed"

    def visit(
        self,
        missing: typing.Callable[[], T_Result],
        creating: typing.Callable[[], T_Result],
        ready: typing.Callable[[], T_Result],
        stale: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContextIndexStatus.MISSING:
            return missing()
        if self is ContextIndexStatus.CREATING:
            return creating()
        if self is ContextIndexStatus.READY:
            return ready()
        if self is ContextIndexStatus.STALE:
            return stale()
        if self is ContextIndexStatus.FAILED:
            return failed()
