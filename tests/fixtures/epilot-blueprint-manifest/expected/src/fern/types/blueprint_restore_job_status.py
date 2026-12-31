

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BlueprintRestoreJobStatus(enum.StrEnum):
    IN_PROGRESS = "IN_PROGRESS"
    SUCCESS = "SUCCESS"
    PARTIAL_SUCCESS = "PARTIAL_SUCCESS"
    FAILED = "FAILED"

    def visit(
        self,
        in_progress: typing.Callable[[], T_Result],
        success: typing.Callable[[], T_Result],
        partial_success: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BlueprintRestoreJobStatus.IN_PROGRESS:
            return in_progress()
        if self is BlueprintRestoreJobStatus.SUCCESS:
            return success()
        if self is BlueprintRestoreJobStatus.PARTIAL_SUCCESS:
            return partial_success()
        if self is BlueprintRestoreJobStatus.FAILED:
            return failed()
