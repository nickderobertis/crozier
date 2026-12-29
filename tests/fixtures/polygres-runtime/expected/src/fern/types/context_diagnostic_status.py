

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextDiagnosticStatus(enum.StrEnum):
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    BLOCKED = "blocked"

    def visit(
        self,
        healthy: typing.Callable[[], T_Result],
        degraded: typing.Callable[[], T_Result],
        blocked: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContextDiagnosticStatus.HEALTHY:
            return healthy()
        if self is ContextDiagnosticStatus.DEGRADED:
            return degraded()
        if self is ContextDiagnosticStatus.BLOCKED:
            return blocked()
