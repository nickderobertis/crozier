

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MoneyMovementReason(enum.StrEnum):
    """
    The reason for the money movement.
    """

    DISPUTE_SETTLEMENT_FEE = "DISPUTE_SETTLEMENT_FEE"
    DISPUTE_SETTLEMENT = "DISPUTE_SETTLEMENT"
    DISPUTE_FEE = "DISPUTE_FEE"
    CHARGEBACK_FEE = "CHARGEBACK_FEE"

    def visit(
        self,
        dispute_settlement_fee: typing.Callable[[], T_Result],
        dispute_settlement: typing.Callable[[], T_Result],
        dispute_fee: typing.Callable[[], T_Result],
        chargeback_fee: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MoneyMovementReason.DISPUTE_SETTLEMENT_FEE:
            return dispute_settlement_fee()
        if self is MoneyMovementReason.DISPUTE_SETTLEMENT:
            return dispute_settlement()
        if self is MoneyMovementReason.DISPUTE_FEE:
            return dispute_fee()
        if self is MoneyMovementReason.CHARGEBACK_FEE:
            return chargeback_fee()
