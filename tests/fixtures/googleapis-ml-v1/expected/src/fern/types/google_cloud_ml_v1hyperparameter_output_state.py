

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudMlV1HyperparameterOutputState(enum.StrEnum):
    """
    Output only. The detailed state of the trial.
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
        if self is GoogleCloudMlV1HyperparameterOutputState.STATE_UNSPECIFIED:
            return state_unspecified()
        if self is GoogleCloudMlV1HyperparameterOutputState.QUEUED:
            return queued()
        if self is GoogleCloudMlV1HyperparameterOutputState.PREPARING:
            return preparing()
        if self is GoogleCloudMlV1HyperparameterOutputState.RUNNING:
            return running()
        if self is GoogleCloudMlV1HyperparameterOutputState.SUCCEEDED:
            return succeeded()
        if self is GoogleCloudMlV1HyperparameterOutputState.FAILED:
            return failed()
        if self is GoogleCloudMlV1HyperparameterOutputState.CANCELLING:
            return cancelling()
        if self is GoogleCloudMlV1HyperparameterOutputState.CANCELLED:
            return cancelled()
