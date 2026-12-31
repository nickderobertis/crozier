

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class JobStatus(enum.StrEnum):
    PENDING = "PENDING"
    STARTED = "STARTED"
    WAITING_USER_ACTION = "WAITING_USER_ACTION"
    REAUTH_REQUIRED = "REAUTH_REQUIRED"
    CANCELED = "CANCELED"
    IN_PROGRESS = "IN_PROGRESS"
    SUCCESS = "SUCCESS"
    PARTIAL_SUCCESS = "PARTIAL_SUCCESS"
    FAILED = "FAILED"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        started: typing.Callable[[], T_Result],
        waiting_user_action: typing.Callable[[], T_Result],
        reauth_required: typing.Callable[[], T_Result],
        canceled: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        success: typing.Callable[[], T_Result],
        partial_success: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is JobStatus.PENDING:
            return pending()
        if self is JobStatus.STARTED:
            return started()
        if self is JobStatus.WAITING_USER_ACTION:
            return waiting_user_action()
        if self is JobStatus.REAUTH_REQUIRED:
            return reauth_required()
        if self is JobStatus.CANCELED:
            return canceled()
        if self is JobStatus.IN_PROGRESS:
            return in_progress()
        if self is JobStatus.SUCCESS:
            return success()
        if self is JobStatus.PARTIAL_SUCCESS:
            return partial_success()
        if self is JobStatus.FAILED:
            return failed()
