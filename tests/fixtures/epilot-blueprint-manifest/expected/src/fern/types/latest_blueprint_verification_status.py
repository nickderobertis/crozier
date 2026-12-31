

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LatestBlueprintVerificationStatus(enum.StrEnum):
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
        if self is LatestBlueprintVerificationStatus.IN_PROGRESS:
            return in_progress()
        if self is LatestBlueprintVerificationStatus.SUCCESS:
            return success()
        if self is LatestBlueprintVerificationStatus.PARTIAL_SUCCESS:
            return partial_success()
        if self is LatestBlueprintVerificationStatus.FAILED:
            return failed()
