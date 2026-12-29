

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnvironmentApprovalState(enum.StrEnum):
    APPROVED = "approved"
    REJECTED = "rejected"
    PENDING = "pending"

    def visit(
        self,
        approved: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnvironmentApprovalState.APPROVED:
            return approved()
        if self is EnvironmentApprovalState.REJECTED:
            return rejected()
        if self is EnvironmentApprovalState.PENDING:
            return pending()
