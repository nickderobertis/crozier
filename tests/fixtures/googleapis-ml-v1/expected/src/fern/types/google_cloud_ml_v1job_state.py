

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudMlV1JobState(enum.StrEnum):
    """
    Output only. The detailed state of a job.
    """

    STATE_UNSPECIFIED = "STATE_UNSPECIFIED"
    QUEUED = "QUEUED"
    PREPARING = "PREPARING"
    RUNNING = "RUNNING"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    CANCELLING = "CANCELLING"
    CANCELLED = "CANCELLED"

    def visit(
        self,
        state_unspecified: typing.Callable[[], T_Result],
        queued: typing.Callable[[], T_Result],
        preparing: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        succeeded: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        cancelling: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudMlV1JobState.STATE_UNSPECIFIED:
            return state_unspecified()
        if self is GoogleCloudMlV1JobState.QUEUED:
            return queued()
        if self is GoogleCloudMlV1JobState.PREPARING:
            return preparing()
        if self is GoogleCloudMlV1JobState.RUNNING:
            return running()
        if self is GoogleCloudMlV1JobState.SUCCEEDED:
            return succeeded()
        if self is GoogleCloudMlV1JobState.FAILED:
            return failed()
        if self is GoogleCloudMlV1JobState.CANCELLING:
            return cancelling()
        if self is GoogleCloudMlV1JobState.CANCELLED:
            return cancelled()
