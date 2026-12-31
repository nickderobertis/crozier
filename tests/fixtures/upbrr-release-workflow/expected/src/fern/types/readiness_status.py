

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReadinessStatus(enum.StrEnum):
    UNKNOWN = "unknown"
    READY = "ready"
    BLOCKED = "blocked"
    INELIGIBLE = "ineligible"
    STALE = "stale"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        ready: typing.Callable[[], T_Result],
        blocked: typing.Callable[[], T_Result],
        ineligible: typing.Callable[[], T_Result],
        stale: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ReadinessStatus.UNKNOWN:
            return unknown()
        if self is ReadinessStatus.READY:
            return ready()
        if self is ReadinessStatus.BLOCKED:
            return blocked()
        if self is ReadinessStatus.INELIGIBLE:
            return ineligible()
        if self is ReadinessStatus.STALE:
            return stale()
