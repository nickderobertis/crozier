

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeProductChargesItemType(enum.StrEnum):
    """
    Type of charge.
    """

    MONTHLY_FEES = "MonthlyFees"
    ANNUAL_FEES = "AnnualFees"
    BALANCE_FALL_BELOW = "BalanceFallBelow"
    OVERDRAFT = "Overdraft"
    DOMESTIC_TRANSACTION = "DomesticTransaction"
    FOREIGN_TRANSACTION = "ForeignTransaction"
    ATM_WITHDRAWAL = "ATMWithdrawal"
    CHEQUE_BOOK = "ChequeBook"
    REPLACEMENT_CHEQUE_BOOK = "ReplacementChequeBook"
    RETURN_CHEQUE = "ReturnCheque"
    CARD_REPLACEMENT = "CardReplacement"
    ACCOUNT_STATEMENT = "AccountStatement"
    LETTER_ISSUED = "LetterIssued"
    ACCOUNT_CLOSURE = "AccountClosure"
    CASH_ADVANCE = "CashAdvance"
    LATE_PAYMENT = "LatePayment"
    BALANCE_TRANSFER = "BalanceTransfer"
    OVER_LIMIT = "OverLimit"
    SALES_VOUCHER_COPY = "SalesVoucherCopy"
    PROCESSING = "Processing"
    FINANCE_CANCELLATION = "FinanceCancellation"
    PARTIAL_PAYMENT = "PartialPayment"
    EARLY_SETTLEMENT = "EarlySettlement"
    FINAL_SETTLEMENT = "FinalSettlement"
    OTHER = "Other"

    def visit(
        self,
        monthly_fees: typing.Callable[[], T_Result],
        annual_fees: typing.Callable[[], T_Result],
        balance_fall_below: typing.Callable[[], T_Result],
        overdraft: typing.Callable[[], T_Result],
        domestic_transaction: typing.Callable[[], T_Result],
        foreign_transaction: typing.Callable[[], T_Result],
        atm_withdrawal: typing.Callable[[], T_Result],
        cheque_book: typing.Callable[[], T_Result],
        replacement_cheque_book: typing.Callable[[], T_Result],
        return_cheque: typing.Callable[[], T_Result],
        card_replacement: typing.Callable[[], T_Result],
        account_statement: typing.Callable[[], T_Result],
        letter_issued: typing.Callable[[], T_Result],
        account_closure: typing.Callable[[], T_Result],
        cash_advance: typing.Callable[[], T_Result],
        late_payment: typing.Callable[[], T_Result],
        balance_transfer: typing.Callable[[], T_Result],
        over_limit: typing.Callable[[], T_Result],
        sales_voucher_copy: typing.Callable[[], T_Result],
        processing: typing.Callable[[], T_Result],
        finance_cancellation: typing.Callable[[], T_Result],
        partial_payment: typing.Callable[[], T_Result],
        early_settlement: typing.Callable[[], T_Result],
        final_settlement: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeProductChargesItemType.MONTHLY_FEES:
            return monthly_fees()
        if self is AeProductChargesItemType.ANNUAL_FEES:
            return annual_fees()
        if self is AeProductChargesItemType.BALANCE_FALL_BELOW:
            return balance_fall_below()
        if self is AeProductChargesItemType.OVERDRAFT:
            return overdraft()
        if self is AeProductChargesItemType.DOMESTIC_TRANSACTION:
            return domestic_transaction()
        if self is AeProductChargesItemType.FOREIGN_TRANSACTION:
            return foreign_transaction()
        if self is AeProductChargesItemType.ATM_WITHDRAWAL:
            return atm_withdrawal()
        if self is AeProductChargesItemType.CHEQUE_BOOK:
            return cheque_book()
        if self is AeProductChargesItemType.REPLACEMENT_CHEQUE_BOOK:
            return replacement_cheque_book()
        if self is AeProductChargesItemType.RETURN_CHEQUE:
            return return_cheque()
        if self is AeProductChargesItemType.CARD_REPLACEMENT:
            return card_replacement()
        if self is AeProductChargesItemType.ACCOUNT_STATEMENT:
            return account_statement()
        if self is AeProductChargesItemType.LETTER_ISSUED:
            return letter_issued()
        if self is AeProductChargesItemType.ACCOUNT_CLOSURE:
            return account_closure()
        if self is AeProductChargesItemType.CASH_ADVANCE:
            return cash_advance()
        if self is AeProductChargesItemType.LATE_PAYMENT:
            return late_payment()
        if self is AeProductChargesItemType.BALANCE_TRANSFER:
            return balance_transfer()
        if self is AeProductChargesItemType.OVER_LIMIT:
            return over_limit()
        if self is AeProductChargesItemType.SALES_VOUCHER_COPY:
            return sales_voucher_copy()
        if self is AeProductChargesItemType.PROCESSING:
            return processing()
        if self is AeProductChargesItemType.FINANCE_CANCELLATION:
            return finance_cancellation()
        if self is AeProductChargesItemType.PARTIAL_PAYMENT:
            return partial_payment()
        if self is AeProductChargesItemType.EARLY_SETTLEMENT:
            return early_settlement()
        if self is AeProductChargesItemType.FINAL_SETTLEMENT:
            return final_settlement()
        if self is AeProductChargesItemType.OTHER:
            return other()
