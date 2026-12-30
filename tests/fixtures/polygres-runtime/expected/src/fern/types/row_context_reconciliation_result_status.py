

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RowContextReconciliationResultStatus(enum.StrEnum):
    COMPLETED = "completed"
    PENDING = "pending"
    PARTIAL_FAILED = "partial_failed"

    def visit(
        self,
        completed: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
        partial_failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RowContextReconciliationResultStatus.COMPLETED:
            return completed()
        if self is RowContextReconciliationResultStatus.PENDING:
            return pending()
        if self is RowContextReconciliationResultStatus.PARTIAL_FAILED:
            return partial_failed()
