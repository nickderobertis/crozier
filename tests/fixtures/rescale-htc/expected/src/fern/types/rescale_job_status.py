

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RescaleJobStatus(enum.StrEnum):
    SUBMITTED_TO_RESCALE = "SUBMITTED_TO_RESCALE"
    SUBMITTED_TO_PROVIDER = "SUBMITTED_TO_PROVIDER"
    RUNNABLE = "RUNNABLE"
    STARTING = "STARTING"
    RUNNING = "RUNNING"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    POD_SUCCEEDED = "POD_SUCCEEDED"
    POD_FAILED = "POD_FAILED"

    def visit(
        self,
        submitted_to_rescale: typing.Callable[[], T_Result],
        submitted_to_provider: typing.Callable[[], T_Result],
        runnable: typing.Callable[[], T_Result],
        starting: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        succeeded: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        pod_succeeded: typing.Callable[[], T_Result],
        pod_failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RescaleJobStatus.SUBMITTED_TO_RESCALE:
            return submitted_to_rescale()
        if self is RescaleJobStatus.SUBMITTED_TO_PROVIDER:
            return submitted_to_provider()
        if self is RescaleJobStatus.RUNNABLE:
            return runnable()
        if self is RescaleJobStatus.STARTING:
            return starting()
        if self is RescaleJobStatus.RUNNING:
            return running()
        if self is RescaleJobStatus.SUCCEEDED:
            return succeeded()
        if self is RescaleJobStatus.FAILED:
            return failed()
        if self is RescaleJobStatus.POD_SUCCEEDED:
            return pod_succeeded()
        if self is RescaleJobStatus.POD_FAILED:
            return pod_failed()
