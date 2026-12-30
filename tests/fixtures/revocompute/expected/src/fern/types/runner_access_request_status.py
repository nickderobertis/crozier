

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunnerAccessRequestStatus(enum.StrEnum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    CANCELLED = "cancelled"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        approved: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RunnerAccessRequestStatus.PENDING:
            return pending()
        if self is RunnerAccessRequestStatus.APPROVED:
            return approved()
        if self is RunnerAccessRequestStatus.REJECTED:
            return rejected()
        if self is RunnerAccessRequestStatus.CANCELLED:
            return cancelled()
