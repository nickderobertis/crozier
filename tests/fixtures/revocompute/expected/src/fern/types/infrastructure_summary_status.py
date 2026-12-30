

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InfrastructureSummaryStatus(enum.StrEnum):
    READY = "READY"
    DEGRADED = "DEGRADED"
    UNAVAILABLE = "UNAVAILABLE"

    def visit(
        self,
        ready: typing.Callable[[], T_Result],
        degraded: typing.Callable[[], T_Result],
        unavailable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InfrastructureSummaryStatus.READY:
            return ready()
        if self is InfrastructureSummaryStatus.DEGRADED:
            return degraded()
        if self is InfrastructureSummaryStatus.UNAVAILABLE:
            return unavailable()
