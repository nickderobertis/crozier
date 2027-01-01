

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BlueprintDependenciesSyncJobStatus(enum.StrEnum):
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
        if self is BlueprintDependenciesSyncJobStatus.IN_PROGRESS:
            return in_progress()
        if self is BlueprintDependenciesSyncJobStatus.SUCCESS:
            return success()
        if self is BlueprintDependenciesSyncJobStatus.FAILED:
            return failed()
        if self is BlueprintDependenciesSyncJobStatus.CANCELED:
            return canceled()
