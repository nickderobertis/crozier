

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CommonBlueprintFieldsInstallationStatus(enum.StrEnum):
    IN_PROGRESS = "IN_PROGRESS"
    CANCELED = "CANCELED"
    PARTIAL = "PARTIAL"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"

    def visit(
        self,
        in_progress: typing.Callable[[], T_Result],
        canceled: typing.Callable[[], T_Result],
        partial: typing.Callable[[], T_Result],
        success: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CommonBlueprintFieldsInstallationStatus.IN_PROGRESS:
            return in_progress()
        if self is CommonBlueprintFieldsInstallationStatus.CANCELED:
            return canceled()
        if self is CommonBlueprintFieldsInstallationStatus.PARTIAL:
            return partial()
        if self is CommonBlueprintFieldsInstallationStatus.SUCCESS:
            return success()
        if self is CommonBlueprintFieldsInstallationStatus.FAILED:
            return failed()
