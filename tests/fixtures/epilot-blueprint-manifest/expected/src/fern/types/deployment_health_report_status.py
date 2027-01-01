

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeploymentHealthReportStatus(enum.StrEnum):
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"

    def visit(
        self,
        running: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DeploymentHealthReportStatus.RUNNING:
            return running()
        if self is DeploymentHealthReportStatus.COMPLETED:
            return completed()
        if self is DeploymentHealthReportStatus.FAILED:
            return failed()
