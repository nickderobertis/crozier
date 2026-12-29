

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BackgroundAgentJobListItemStatus(enum.StrEnum):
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
        if self is BackgroundAgentJobListItemStatus.QUEUED:
            return queued()
        if self is BackgroundAgentJobListItemStatus.RUNNING:
            return running()
        if self is BackgroundAgentJobListItemStatus.WAITING_ON_USER:
            return waiting_on_user()
        if self is BackgroundAgentJobListItemStatus.SUCCEEDED:
            return succeeded()
        if self is BackgroundAgentJobListItemStatus.FAILED:
            return failed()
        if self is BackgroundAgentJobListItemStatus.STOPPED:
            return stopped()
