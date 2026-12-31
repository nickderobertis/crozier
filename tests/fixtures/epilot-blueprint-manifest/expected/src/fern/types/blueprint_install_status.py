

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BlueprintInstallStatus(enum.StrEnum):
    SUCCESS = "SUCCESS"
    PARTIAL = "PARTIAL"
    FAILED = "FAILED"

    def visit(
        self,
        success: typing.Callable[[], T_Result],
        partial: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BlueprintInstallStatus.SUCCESS:
            return success()
        if self is BlueprintInstallStatus.PARTIAL:
            return partial()
        if self is BlueprintInstallStatus.FAILED:
            return failed()
