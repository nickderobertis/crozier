

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class HealthCheckResponseWorkersValueStatus(enum.StrEnum):
    HEALTHY = "healthy"

    def visit(self, healthy: typing.Callable[[], T_Result]) -> T_Result:
        if self is HealthCheckResponseWorkersValueStatus.HEALTHY:
            return healthy()
