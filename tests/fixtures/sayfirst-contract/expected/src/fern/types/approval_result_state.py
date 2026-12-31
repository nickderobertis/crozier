

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ApprovalResultState(enum.StrEnum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    EXPIRED = "expired"
    UNKNOWN = "unknown"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        approved: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ApprovalResultState.PENDING:
            return pending()
        if self is ApprovalResultState.APPROVED:
            return approved()
        if self is ApprovalResultState.REJECTED:
            return rejected()
        if self is ApprovalResultState.EXPIRED:
            return expired()
        if self is ApprovalResultState.UNKNOWN:
            return unknown()
