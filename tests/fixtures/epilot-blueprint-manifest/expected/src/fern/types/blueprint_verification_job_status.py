

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BlueprintVerificationJobStatus(enum.StrEnum):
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
        if self is BlueprintVerificationJobStatus.IN_PROGRESS:
            return in_progress()
        if self is BlueprintVerificationJobStatus.SUCCESS:
            return success()
        if self is BlueprintVerificationJobStatus.PARTIAL_SUCCESS:
            return partial_success()
        if self is BlueprintVerificationJobStatus.FAILED:
            return failed()
