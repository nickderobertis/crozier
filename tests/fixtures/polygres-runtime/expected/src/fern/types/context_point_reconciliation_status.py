

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextPointReconciliationStatus(enum.StrEnum):
    PENDING = "pending"
    RECONCILING = "reconciling"
    CURRENT = "current"
    STALE = "stale"
    FAILED = "failed"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        reconciling: typing.Callable[[], T_Result],
        current: typing.Callable[[], T_Result],
        stale: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContextPointReconciliationStatus.PENDING:
            return pending()
        if self is ContextPointReconciliationStatus.RECONCILING:
            return reconciling()
        if self is ContextPointReconciliationStatus.CURRENT:
            return current()
        if self is ContextPointReconciliationStatus.STALE:
            return stale()
        if self is ContextPointReconciliationStatus.FAILED:
            return failed()
