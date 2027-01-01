

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HealthStatus(enum.StrEnum):
    OK = "ok"
    DEGRADED = "degraded"
    DOWN = "down"

    def visit(
        self,
        ok: typing.Callable[[], T_Result],
        degraded: typing.Callable[[], T_Result],
        down: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HealthStatus.OK:
            return ok()
        if self is HealthStatus.DEGRADED:
            return degraded()
        if self is HealthStatus.DOWN:
            return down()
