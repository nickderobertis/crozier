

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SystemRequestStatus(enum.StrEnum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        approved: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SystemRequestStatus.PENDING:
            return pending()
        if self is SystemRequestStatus.APPROVED:
            return approved()
        if self is SystemRequestStatus.REJECTED:
            return rejected()
