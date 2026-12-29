

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CbuaeTransactionTransactionType(enum.StrEnum):
    """
    The type of transaction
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
        if self is CbuaeTransactionTransactionType.POS:
            return pos()
        if self is CbuaeTransactionTransactionType.E_COMMERCE:
            return e_commerce()
        if self is CbuaeTransactionTransactionType.ATM:
            return atm()
        if self is CbuaeTransactionTransactionType.BILL_PAYMENTS:
            return bill_payments()
        if self is CbuaeTransactionTransactionType.LOCAL_BANK_TRANSFER:
            return local_bank_transfer()
        if self is CbuaeTransactionTransactionType.SAME_BANK_TRANSFER:
            return same_bank_transfer()
        if self is CbuaeTransactionTransactionType.INTERNATIONAL_TRANSFER:
            return international_transfer()
        if self is CbuaeTransactionTransactionType.TELLER:
            return teller()
        if self is CbuaeTransactionTransactionType.CHEQUE:
            return cheque()
        if self is CbuaeTransactionTransactionType.OTHER:
            return other()
