

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetItemsIdTransactionsRequestStatus(enum.StrEnum):
    PENDING = "pending"
    SETTLED = "settled"
    CANCELLED = "cancelled"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        settled: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetItemsIdTransactionsRequestStatus.PENDING:
            return pending()
        if self is GetItemsIdTransactionsRequestStatus.SETTLED:
            return settled()
        if self is GetItemsIdTransactionsRequestStatus.CANCELLED:
            return cancelled()
