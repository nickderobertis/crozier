

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InfrastructureComponentStatus(enum.StrEnum):
    READY = "READY"
    DEGRADED = "DEGRADED"
    UNAVAILABLE = "UNAVAILABLE"

    def visit(
        self,
        ready: typing.Callable[[], T_Result],
        degraded: typing.Callable[[], T_Result],
        unavailable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InfrastructureComponentStatus.READY:
            return ready()
        if self is InfrastructureComponentStatus.DEGRADED:
            return degraded()
        if self is InfrastructureComponentStatus.UNAVAILABLE:
            return unavailable()
