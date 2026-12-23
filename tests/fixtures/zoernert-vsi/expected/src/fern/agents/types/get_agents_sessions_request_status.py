

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetAgentsSessionsRequestStatus(enum.StrEnum):
    CREATED = "created"
    RUNNING = "running"
    PAUSED = "paused"
    COMPLETED = "completed"
    STOPPED = "stopped"
    ERROR = "error"

    def visit(
        self,
        created: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        paused: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        stopped: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetAgentsSessionsRequestStatus.CREATED:
            return created()
        if self is GetAgentsSessionsRequestStatus.RUNNING:
            return running()
        if self is GetAgentsSessionsRequestStatus.PAUSED:
            return paused()
        if self is GetAgentsSessionsRequestStatus.COMPLETED:
            return completed()
        if self is GetAgentsSessionsRequestStatus.STOPPED:
            return stopped()
        if self is GetAgentsSessionsRequestStatus.ERROR:
            return error()
