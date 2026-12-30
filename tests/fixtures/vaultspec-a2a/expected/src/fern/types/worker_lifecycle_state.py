

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WorkerLifecycleState(enum.StrEnum):
    """
    The gateway-owned worker's rung on the cold-to-execution ladder.

    ``cold`` is the pre-demand resting state: no worker exists yet and one is
    startable on first execution demand. It is informational, never degradation.
    ``starting`` is the single-flight startup window, ``ready`` is an up and
    reachable worker, and ``unavailable`` is a worker that started but is down or
    restarting after demand.
    """

    COLD = "cold"
    STARTING = "starting"
    READY = "ready"
    UNAVAILABLE = "unavailable"

    def visit(
        self,
        cold: typing.Callable[[], T_Result],
        starting: typing.Callable[[], T_Result],
        ready: typing.Callable[[], T_Result],
        unavailable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WorkerLifecycleState.COLD:
            return cold()
        if self is WorkerLifecycleState.STARTING:
            return starting()
        if self is WorkerLifecycleState.READY:
            return ready()
        if self is WorkerLifecycleState.UNAVAILABLE:
            return unavailable()
