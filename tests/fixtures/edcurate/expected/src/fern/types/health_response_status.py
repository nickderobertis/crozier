

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HealthResponseStatus(enum.StrEnum):
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"

    def visit(
        self,
        healthy: typing.Callable[[], T_Result],
        degraded: typing.Callable[[], T_Result],
        unhealthy: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HealthResponseStatus.HEALTHY:
            return healthy()
        if self is HealthResponseStatus.DEGRADED:
            return degraded()
        if self is HealthResponseStatus.UNHEALTHY:
            return unhealthy()
