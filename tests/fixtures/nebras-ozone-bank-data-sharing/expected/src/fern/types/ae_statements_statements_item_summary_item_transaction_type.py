

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeStatementsStatementsItemSummaryItemTransactionType(enum.StrEnum):
    """
    Type of transaction activity.
    """

    POS = "POS"
    E_COMMERCE = "ECommerce"
    ATM = "ATM"
    BILL_PAYMENTS = "BillPayments"
    LOCAL_BANK_TRANSFER = "LocalBankTransfer"
    SAME_BANK_TRANSFER = "SameBankTransfer"
    INTERNATIONAL_TRANSFER = "InternationalTransfer"
    TELLER = "Teller"
    CHEQUE = "Cheque"
    OTHER = "Other"

    def visit(
        self,
        pos: typing.Callable[[], T_Result],
        e_commerce: typing.Callable[[], T_Result],
        atm: typing.Callable[[], T_Result],
        bill_payments: typing.Callable[[], T_Result],
        local_bank_transfer: typing.Callable[[], T_Result],
        same_bank_transfer: typing.Callable[[], T_Result],
        international_transfer: typing.Callable[[], T_Result],
        teller: typing.Callable[[], T_Result],
        cheque: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeStatementsStatementsItemSummaryItemTransactionType.POS:
            return pos()
        if self is AeStatementsStatementsItemSummaryItemTransactionType.E_COMMERCE:
            return e_commerce()
        if self is AeStatementsStatementsItemSummaryItemTransactionType.ATM:
            return atm()
        if self is AeStatementsStatementsItemSummaryItemTransactionType.BILL_PAYMENTS:
            return bill_payments()
        if self is AeStatementsStatementsItemSummaryItemTransactionType.LOCAL_BANK_TRANSFER:
            return local_bank_transfer()
        if self is AeStatementsStatementsItemSummaryItemTransactionType.SAME_BANK_TRANSFER:
            return same_bank_transfer()
        if self is AeStatementsStatementsItemSummaryItemTransactionType.INTERNATIONAL_TRANSFER:
            return international_transfer()
        if self is AeStatementsStatementsItemSummaryItemTransactionType.TELLER:
            return teller()
        if self is AeStatementsStatementsItemSummaryItemTransactionType.CHEQUE:
            return cheque()
        if self is AeStatementsStatementsItemSummaryItemTransactionType.OTHER:
            return other()
