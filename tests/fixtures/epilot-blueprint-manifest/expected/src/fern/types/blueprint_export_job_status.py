

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BlueprintExportJobStatus(enum.StrEnum):
    IN_PROGRESS = "IN_PROGRESS"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"
    CANCELED = "CANCELED"

    def visit(
        self,
        in_progress: typing.Callable[[], T_Result],
        success: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        canceled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BlueprintExportJobStatus.IN_PROGRESS:
            return in_progress()
        if self is BlueprintExportJobStatus.SUCCESS:
            return success()
        if self is BlueprintExportJobStatus.FAILED:
            return failed()
        if self is BlueprintExportJobStatus.CANCELED:
            return canceled()
