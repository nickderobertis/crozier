

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PreflightAdmissionInfrastructureStatus(enum.StrEnum):
    READY = "READY"
    DEGRADED = "DEGRADED"
    UNAVAILABLE = "UNAVAILABLE"

    def visit(
        self,
        ready: typing.Callable[[], T_Result],
        degraded: typing.Callable[[], T_Result],
        unavailable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PreflightAdmissionInfrastructureStatus.READY:
            return ready()
        if self is PreflightAdmissionInfrastructureStatus.DEGRADED:
            return degraded()
        if self is PreflightAdmissionInfrastructureStatus.UNAVAILABLE:
            return unavailable()
