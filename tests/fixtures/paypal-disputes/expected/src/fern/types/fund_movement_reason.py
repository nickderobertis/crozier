

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FundMovementReason(enum.StrEnum):
    """
    The reason for the fund movement.
    """

    REVERSED_TRANSACTION_FEE = "REVERSED_TRANSACTION_FEE"
    DISPUTE_SETTLEMENT = "DISPUTE_SETTLEMENT"
    DISPUTE_FEE = "DISPUTE_FEE"
    CHARGEBACK_FEE = "CHARGEBACK_FEE"

    def visit(
        self,
        reversed_transaction_fee: typing.Callable[[], T_Result],
        dispute_settlement: typing.Callable[[], T_Result],
        dispute_fee: typing.Callable[[], T_Result],
        chargeback_fee: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FundMovementReason.REVERSED_TRANSACTION_FEE:
            return reversed_transaction_fee()
        if self is FundMovementReason.DISPUTE_SETTLEMENT:
            return dispute_settlement()
        if self is FundMovementReason.DISPUTE_FEE:
            return dispute_fee()
        if self is FundMovementReason.CHARGEBACK_FEE:
            return chargeback_fee()
