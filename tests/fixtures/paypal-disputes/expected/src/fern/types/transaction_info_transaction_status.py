

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TransactionInfoTransactionStatus(enum.StrEnum):
    """
    The transaction status.
    """

    COMPLETED = "COMPLETED"
    UNCLAIMED = "UNCLAIMED"
    DENIED = "DENIED"
    FAILED = "FAILED"
    HELD = "HELD"
    PENDING = "PENDING"
    PARTIALLY_REFUNDED = "PARTIALLY_REFUNDED"
    REFUNDED = "REFUNDED"
    REVERSED = "REVERSED"
    CANCELLED = "CANCELLED"

    def visit(
        self,
        completed: typing.Callable[[], T_Result],
        unclaimed: typing.Callable[[], T_Result],
        denied: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        held: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
        partially_refunded: typing.Callable[[], T_Result],
        refunded: typing.Callable[[], T_Result],
        reversed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TransactionInfoTransactionStatus.COMPLETED:
            return completed()
        if self is TransactionInfoTransactionStatus.UNCLAIMED:
            return unclaimed()
        if self is TransactionInfoTransactionStatus.DENIED:
            return denied()
        if self is TransactionInfoTransactionStatus.FAILED:
            return failed()
        if self is TransactionInfoTransactionStatus.HELD:
            return held()
        if self is TransactionInfoTransactionStatus.PENDING:
            return pending()
        if self is TransactionInfoTransactionStatus.PARTIALLY_REFUNDED:
            return partially_refunded()
        if self is TransactionInfoTransactionStatus.REFUNDED:
            return refunded()
        if self is TransactionInfoTransactionStatus.REVERSED:
            return reversed()
        if self is TransactionInfoTransactionStatus.CANCELLED:
            return cancelled()
