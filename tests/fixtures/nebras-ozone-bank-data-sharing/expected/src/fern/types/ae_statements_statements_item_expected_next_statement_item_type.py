

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeStatementsStatementsItemExpectedNextStatementItemType(enum.StrEnum):
    """
    Statement type.
    """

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
    ) -> T_Result:
        if self is AeStatementsStatementsItemExpectedNextStatementItemType.PURCHASE:
            return purchase()
        if self is AeStatementsStatementsItemExpectedNextStatementItemType.REVERSAL:
            return reversal()
        if self is AeStatementsStatementsItemExpectedNextStatementItemType.REFUND:
            return refund()
        if self is AeStatementsStatementsItemExpectedNextStatementItemType.WITHDRAWAL:
            return withdrawal()
        if self is AeStatementsStatementsItemExpectedNextStatementItemType.WITHDRAWAL_REVERSAL:
            return withdrawal_reversal()
        if self is AeStatementsStatementsItemExpectedNextStatementItemType.DEPOSIT:
            return deposit()
        if self is AeStatementsStatementsItemExpectedNextStatementItemType.DEPOSIT_REVERSAL:
            return deposit_reversal()
        if self is AeStatementsStatementsItemExpectedNextStatementItemType.MONEY_TRANSFER:
            return money_transfer()
        if self is AeStatementsStatementsItemExpectedNextStatementItemType.REPAYMENTS:
            return repayments()
        if self is AeStatementsStatementsItemExpectedNextStatementItemType.INTEREST:
            return interest()
        if self is AeStatementsStatementsItemExpectedNextStatementItemType.FEE:
            return fee()
        if self is AeStatementsStatementsItemExpectedNextStatementItemType.CHARGES:
            return charges()
        if self is AeStatementsStatementsItemExpectedNextStatementItemType.PROFIT:
            return profit()
        if self is AeStatementsStatementsItemExpectedNextStatementItemType.DISBURSEMENT:
            return disbursement()
        if self is AeStatementsStatementsItemExpectedNextStatementItemType.ADJUSTMENT:
            return adjustment()
        if self is AeStatementsStatementsItemExpectedNextStatementItemType.TAX:
            return tax()
        if self is AeStatementsStatementsItemExpectedNextStatementItemType.REWARDS:
            return rewards()
        if self is AeStatementsStatementsItemExpectedNextStatementItemType.NOT_APPLICABLE:
            return not_applicable()
