

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class JobRecordStatus(enum.StrEnum):
    QUEUED = "queued"
    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"

    def visit(
        self,
        queued: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        succeeded: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is JobRecordStatus.QUEUED:
            return queued()
        if self is JobRecordStatus.RUNNING:
            return running()
        if self is JobRecordStatus.SUCCEEDED:
            return succeeded()
        if self is JobRecordStatus.FAILED:
            return failed()
