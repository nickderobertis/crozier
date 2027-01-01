

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BlueprintValidateJobStatus(enum.StrEnum):
    IN_PROGRESS = "IN_PROGRESS"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"

    def visit(
        self,
        in_progress: typing.Callable[[], T_Result],
        success: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BlueprintValidateJobStatus.IN_PROGRESS:
            return in_progress()
        if self is BlueprintValidateJobStatus.SUCCESS:
            return success()
        if self is BlueprintValidateJobStatus.FAILED:
            return failed()
