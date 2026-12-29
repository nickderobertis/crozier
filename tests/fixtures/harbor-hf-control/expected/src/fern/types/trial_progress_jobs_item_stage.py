

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrialProgressJobsItemStage(enum.StrEnum):
    QUEUED = "queued"
    RUNNING = "running"
    STOPPED = "stopped"
    ERROR = "error"

    def visit(
        self,
        queued: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        stopped: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TrialProgressJobsItemStage.QUEUED:
            return queued()
        if self is TrialProgressJobsItemStage.RUNNING:
            return running()
        if self is TrialProgressJobsItemStage.STOPPED:
            return stopped()
        if self is TrialProgressJobsItemStage.ERROR:
            return error()
