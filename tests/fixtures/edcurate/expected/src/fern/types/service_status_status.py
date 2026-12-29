

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ServiceStatusStatus(enum.StrEnum):
    HEALTHY = "healthy"
    UNHEALTHY = "unhealthy"

    def visit(self, healthy: typing.Callable[[], T_Result], unhealthy: typing.Callable[[], T_Result]) -> T_Result:
        if self is ServiceStatusStatus.HEALTHY:
            return healthy()
        if self is ServiceStatusStatus.UNHEALTHY:
            return unhealthy()
