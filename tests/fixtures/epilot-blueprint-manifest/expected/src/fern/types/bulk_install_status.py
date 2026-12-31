

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BulkInstallStatus(enum.StrEnum):
    """
    Aggregate status for a bulk install or one of its targets.
    - `QUEUED`: not started yet
    - `IN_PROGRESS`: at least one target queued/in-progress, not all done
    - `SUCCESS`: all targets succeeded
    - `PARTIAL_SUCCESS`: all targets terminal with a mix of success/partial/failure
    - `FAILED`: all targets terminal and none succeeded or partially succeeded
    """

    QUEUED = "QUEUED"
    IN_PROGRESS = "IN_PROGRESS"
    SUCCESS = "SUCCESS"
    PARTIAL_SUCCESS = "PARTIAL_SUCCESS"
    FAILED = "FAILED"

    def visit(
        self,
        queued: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        success: typing.Callable[[], T_Result],
        partial_success: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BulkInstallStatus.QUEUED:
            return queued()
        if self is BulkInstallStatus.IN_PROGRESS:
            return in_progress()
        if self is BulkInstallStatus.SUCCESS:
            return success()
        if self is BulkInstallStatus.PARTIAL_SUCCESS:
            return partial_success()
        if self is BulkInstallStatus.FAILED:
            return failed()
