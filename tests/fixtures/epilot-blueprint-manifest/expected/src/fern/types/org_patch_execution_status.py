

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OrgPatchExecutionStatus(enum.StrEnum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    SUCCESS = "success"
    FAILED = "failed"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        success: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OrgPatchExecutionStatus.PENDING:
            return pending()
        if self is OrgPatchExecutionStatus.IN_PROGRESS:
            return in_progress()
        if self is OrgPatchExecutionStatus.SUCCESS:
            return success()
        if self is OrgPatchExecutionStatus.FAILED:
            return failed()
