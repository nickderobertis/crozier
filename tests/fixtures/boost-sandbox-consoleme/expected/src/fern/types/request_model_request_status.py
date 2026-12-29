

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RequestModelRequestStatus(enum.StrEnum):
    PENDING = "pending"
    CANCELLED = "cancelled"
    APPROVED = "approved"
    REJECTED = "rejected"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        approved: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RequestModelRequestStatus.PENDING:
            return pending()
        if self is RequestModelRequestStatus.CANCELLED:
            return cancelled()
        if self is RequestModelRequestStatus.APPROVED:
            return approved()
        if self is RequestModelRequestStatus.REJECTED:
            return rejected()
