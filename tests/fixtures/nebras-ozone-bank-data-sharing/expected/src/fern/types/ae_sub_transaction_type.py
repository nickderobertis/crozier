

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeSubTransactionType(enum.StrEnum):
    PURCHASE = "Purchase"
    REVERSAL = "Reversal"
    REFUND = "Refund"
    WITHDRAWAL = "Withdrawal"
    WITHDRAWAL_REVERSAL = "WithdrawalReversal"
    DEPOSIT = "Deposit"
    DEPOSIT_REVERSAL = "DepositReversal"
    MONEY_TRANSFER = "MoneyTransfer"
    REPAYMENTS = "Repayments"
    INTEREST = "Interest"
    FEE = "Fee"
    CHARGES = "Charges"
    PROFIT = "Profit"
    DISBURSEMENT = "Disbursement"
    ADJUSTMENT = "Adjustment"
    TAX = "Tax"
    REWARDS = "Rewards"
    NOT_APPLICABLE = "NotApplicable"
    LEASE_REPAYMENT = "LeaseRepayment"

    def visit(
        self,
        purchase: typing.Callable[[], T_Result],
        reversal: typing.Callable[[], T_Result],
        refund: typing.Callable[[], T_Result],
        withdrawal: typing.Callable[[], T_Result],
        withdrawal_reversal: typing.Callable[[], T_Result],
        deposit: typing.Callable[[], T_Result],
        deposit_reversal: typing.Callable[[], T_Result],
        money_transfer: typing.Callable[[], T_Result],
        repayments: typing.Callable[[], T_Result],
        interest: typing.Callable[[], T_Result],
        fee: typing.Callable[[], T_Result],
        charges: typing.Callable[[], T_Result],
        profit: typing.Callable[[], T_Result],
        disbursement: typing.Callable[[], T_Result],
        adjustment: typing.Callable[[], T_Result],
        tax: typing.Callable[[], T_Result],
        rewards: typing.Callable[[], T_Result],
        not_applicable: typing.Callable[[], T_Result],
        lease_repayment: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeSubTransactionType.PURCHASE:
            return purchase()
        if self is AeSubTransactionType.REVERSAL:
            return reversal()
        if self is AeSubTransactionType.REFUND:
            return refund()
        if self is AeSubTransactionType.WITHDRAWAL:
            return withdrawal()
        if self is AeSubTransactionType.WITHDRAWAL_REVERSAL:
            return withdrawal_reversal()
        if self is AeSubTransactionType.DEPOSIT:
            return deposit()
        if self is AeSubTransactionType.DEPOSIT_REVERSAL:
            return deposit_reversal()
        if self is AeSubTransactionType.MONEY_TRANSFER:
            return money_transfer()
        if self is AeSubTransactionType.REPAYMENTS:
            return repayments()
        if self is AeSubTransactionType.INTEREST:
            return interest()
        if self is AeSubTransactionType.FEE:
            return fee()
        if self is AeSubTransactionType.CHARGES:
            return charges()
        if self is AeSubTransactionType.PROFIT:
            return profit()
        if self is AeSubTransactionType.DISBURSEMENT:
            return disbursement()
        if self is AeSubTransactionType.ADJUSTMENT:
            return adjustment()
        if self is AeSubTransactionType.TAX:
            return tax()
        if self is AeSubTransactionType.REWARDS:
            return rewards()
        if self is AeSubTransactionType.NOT_APPLICABLE:
            return not_applicable()
        if self is AeSubTransactionType.LEASE_REPAYMENT:
            return lease_repayment()
