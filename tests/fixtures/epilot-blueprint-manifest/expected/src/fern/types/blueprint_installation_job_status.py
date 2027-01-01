

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BlueprintInstallationJobStatus(enum.StrEnum):
    IN_PROGRESS = "IN_PROGRESS"
    WAITING_USER_ACTION = "WAITING_USER_ACTION"
    REAUTH_REQUIRED = "REAUTH_REQUIRED"
    CANCELED = "CANCELED"
    SUCCESS = "SUCCESS"
    PARTIAL_SUCCESS = "PARTIAL_SUCCESS"
    FAILED = "FAILED"

    def visit(
        self,
        in_progress: typing.Callable[[], T_Result],
        waiting_user_action: typing.Callable[[], T_Result],
        reauth_required: typing.Callable[[], T_Result],
        canceled: typing.Callable[[], T_Result],
        success: typing.Callable[[], T_Result],
        partial_success: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BlueprintInstallationJobStatus.IN_PROGRESS:
            return in_progress()
        if self is BlueprintInstallationJobStatus.WAITING_USER_ACTION:
            return waiting_user_action()
        if self is BlueprintInstallationJobStatus.REAUTH_REQUIRED:
            return reauth_required()
        if self is BlueprintInstallationJobStatus.CANCELED:
            return canceled()
        if self is BlueprintInstallationJobStatus.SUCCESS:
            return success()
        if self is BlueprintInstallationJobStatus.PARTIAL_SUCCESS:
            return partial_success()
        if self is BlueprintInstallationJobStatus.FAILED:
            return failed()
