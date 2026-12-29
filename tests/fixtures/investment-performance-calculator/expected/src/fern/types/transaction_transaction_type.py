

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TransactionTransactionType(enum.StrEnum):
    """
    Transaction type
    """

    BUY = "buy"
    SELL = "sell"
    DEPOSIT = "deposit"
    WITHDRAWAL = "withdrawal"
    DIVIDEND = "dividend"
    INTEREST = "interest"
    FEE = "fee"
    TRANSFER = "transfer"
    SPLIT = "split"
    OTHER = "other"

    def visit(
        self,
        buy: typing.Callable[[], T_Result],
        sell: typing.Callable[[], T_Result],
        deposit: typing.Callable[[], T_Result],
        withdrawal: typing.Callable[[], T_Result],
        dividend: typing.Callable[[], T_Result],
        interest: typing.Callable[[], T_Result],
        fee: typing.Callable[[], T_Result],
        transfer: typing.Callable[[], T_Result],
        split: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TransactionTransactionType.BUY:
            return buy()
        if self is TransactionTransactionType.SELL:
            return sell()
        if self is TransactionTransactionType.DEPOSIT:
            return deposit()
        if self is TransactionTransactionType.WITHDRAWAL:
            return withdrawal()
        if self is TransactionTransactionType.DIVIDEND:
            return dividend()
        if self is TransactionTransactionType.INTEREST:
            return interest()
        if self is TransactionTransactionType.FEE:
            return fee()
        if self is TransactionTransactionType.TRANSFER:
            return transfer()
        if self is TransactionTransactionType.SPLIT:
            return split()
        if self is TransactionTransactionType.OTHER:
            return other()
