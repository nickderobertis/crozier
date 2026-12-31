

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeployStatus(enum.StrEnum):
    WAITING = "waiting"
    QUEUED = "queued"
    BUILDING = "building"
    BUILT = "built"
    SCANNING = "scanning"
    DEPLOYING = "deploying"
    READY = "ready"
    LIVE = "live"
    SUPERSEDED = "superseded"
    FAILED = "failed"
    CANCELED = "canceled"

    def visit(
        self,
        waiting: typing.Callable[[], T_Result],
        queued: typing.Callable[[], T_Result],
        building: typing.Callable[[], T_Result],
        built: typing.Callable[[], T_Result],
        scanning: typing.Callable[[], T_Result],
        deploying: typing.Callable[[], T_Result],
        ready: typing.Callable[[], T_Result],
        live: typing.Callable[[], T_Result],
        superseded: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        canceled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DeployStatus.WAITING:
            return waiting()
        if self is DeployStatus.QUEUED:
            return queued()
        if self is DeployStatus.BUILDING:
            return building()
        if self is DeployStatus.BUILT:
            return built()
        if self is DeployStatus.SCANNING:
            return scanning()
        if self is DeployStatus.DEPLOYING:
            return deploying()
        if self is DeployStatus.READY:
            return ready()
        if self is DeployStatus.LIVE:
            return live()
        if self is DeployStatus.SUPERSEDED:
            return superseded()
        if self is DeployStatus.FAILED:
            return failed()
        if self is DeployStatus.CANCELED:
            return canceled()
