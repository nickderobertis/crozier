

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AgentComputerWorkerItemStatus(enum.StrEnum):
    READY = "ready"
    STALE = "stale"
    DRAINING = "draining"
    STOPPED = "stopped"

    def visit(
        self,
        ready: typing.Callable[[], T_Result],
        stale: typing.Callable[[], T_Result],
        draining: typing.Callable[[], T_Result],
        stopped: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AgentComputerWorkerItemStatus.READY:
            return ready()
        if self is AgentComputerWorkerItemStatus.STALE:
            return stale()
        if self is AgentComputerWorkerItemStatus.DRAINING:
            return draining()
        if self is AgentComputerWorkerItemStatus.STOPPED:
            return stopped()
