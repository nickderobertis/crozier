

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudContentwarehouseV1Beta1InitializeProjectResponseState(enum.StrEnum):
    """
    The state of the project initialization process.
    """

    STATE_UNSPECIFIED = "STATE_UNSPECIFIED"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"
    RUNNING = "RUNNING"

    def visit(
        self,
        state_unspecified: typing.Callable[[], T_Result],
        succeeded: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudContentwarehouseV1Beta1InitializeProjectResponseState.STATE_UNSPECIFIED:
            return state_unspecified()
        if self is GoogleCloudContentwarehouseV1Beta1InitializeProjectResponseState.SUCCEEDED:
            return succeeded()
        if self is GoogleCloudContentwarehouseV1Beta1InitializeProjectResponseState.FAILED:
            return failed()
        if self is GoogleCloudContentwarehouseV1Beta1InitializeProjectResponseState.CANCELLED:
            return cancelled()
        if self is GoogleCloudContentwarehouseV1Beta1InitializeProjectResponseState.RUNNING:
            return running()
