

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AnkoleWebBackgroundAgentJobControllerIndexRequestStatus(enum.StrEnum):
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
        if self is AnkoleWebBackgroundAgentJobControllerIndexRequestStatus.QUEUED:
            return queued()
        if self is AnkoleWebBackgroundAgentJobControllerIndexRequestStatus.RUNNING:
            return running()
        if self is AnkoleWebBackgroundAgentJobControllerIndexRequestStatus.WAITING_ON_USER:
            return waiting_on_user()
        if self is AnkoleWebBackgroundAgentJobControllerIndexRequestStatus.SUCCEEDED:
            return succeeded()
        if self is AnkoleWebBackgroundAgentJobControllerIndexRequestStatus.FAILED:
            return failed()
        if self is AnkoleWebBackgroundAgentJobControllerIndexRequestStatus.STOPPED:
            return stopped()
