

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BackgroundAgentJobItemStatus(enum.StrEnum):
    QUEUED = "queued"
    RUNNING = "running"
    WAITING_ON_USER = "waiting_on_user"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    STOPPED = "stopped"

    def visit(
        self,
        queued: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        waiting_on_user: typing.Callable[[], T_Result],
        succeeded: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        stopped: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BackgroundAgentJobItemStatus.QUEUED:
            return queued()
        if self is BackgroundAgentJobItemStatus.RUNNING:
            return running()
        if self is BackgroundAgentJobItemStatus.WAITING_ON_USER:
            return waiting_on_user()
        if self is BackgroundAgentJobItemStatus.SUCCEEDED:
            return succeeded()
        if self is BackgroundAgentJobItemStatus.FAILED:
            return failed()
        if self is BackgroundAgentJobItemStatus.STOPPED:
            return stopped()
