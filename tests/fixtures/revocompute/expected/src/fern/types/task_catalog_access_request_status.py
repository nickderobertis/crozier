

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TaskCatalogAccessRequestStatus(enum.StrEnum):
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
        if self is TaskCatalogAccessRequestStatus.PENDING:
            return pending()
        if self is TaskCatalogAccessRequestStatus.APPROVED:
            return approved()
        if self is TaskCatalogAccessRequestStatus.REJECTED:
            return rejected()
        if self is TaskCatalogAccessRequestStatus.CANCELLED:
            return cancelled()
