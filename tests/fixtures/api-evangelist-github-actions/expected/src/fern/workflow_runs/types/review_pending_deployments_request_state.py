

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ReviewPendingDeploymentsRequestState(enum.StrEnum):
    APPROVED = "approved"
    REJECTED = "rejected"

    def visit(self, approved: typing.Callable[[], T_Result], rejected: typing.Callable[[], T_Result]) -> T_Result:
        if self is ReviewPendingDeploymentsRequestState.APPROVED:
            return approved()
        if self is ReviewPendingDeploymentsRequestState.REJECTED:
            return rejected()
