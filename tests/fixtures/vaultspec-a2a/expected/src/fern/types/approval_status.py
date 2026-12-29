

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ApprovalStatus(enum.StrEnum):
    """
    Durable lifecycle for plan approval state on a thread.
    """

    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    SUPERSEDED = "superseded"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        approved: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
        superseded: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ApprovalStatus.PENDING:
            return pending()
        if self is ApprovalStatus.APPROVED:
            return approved()
        if self is ApprovalStatus.REJECTED:
            return rejected()
        if self is ApprovalStatus.SUPERSEDED:
            return superseded()
