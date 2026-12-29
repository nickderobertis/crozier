

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class JobStatus(enum.StrEnum):
    """
    The current status of the job.
    """

    INVALID = "Invalid"
    RUNNING = "Running"
    SUCCEEDED = "Succeeded"
    FAILED = "Failed"
    CANCELED = "Canceled"
    PAUSED = "Paused"
    SCHEDULED = "Scheduled"

    def visit(
        self,
        invalid: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        succeeded: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        canceled: typing.Callable[[], T_Result],
        paused: typing.Callable[[], T_Result],
        scheduled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is JobStatus.INVALID:
            return invalid()
        if self is JobStatus.RUNNING:
            return running()
        if self is JobStatus.SUCCEEDED:
            return succeeded()
        if self is JobStatus.FAILED:
            return failed()
        if self is JobStatus.CANCELED:
            return canceled()
        if self is JobStatus.PAUSED:
            return paused()
        if self is JobStatus.SCHEDULED:
            return scheduled()
