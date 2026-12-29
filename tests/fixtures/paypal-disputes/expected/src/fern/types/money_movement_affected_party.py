

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MoneyMovementAffectedParty(enum.StrEnum):
    """
    The affected party in the money movement.
    """

    SELLER = "SELLER"
    BUYER = "BUYER"
    PAYMENT_PROCESSOR = "PAYMENT_PROCESSOR"

    def visit(
        self,
        seller: typing.Callable[[], T_Result],
        buyer: typing.Callable[[], T_Result],
        payment_processor: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MoneyMovementAffectedParty.SELLER:
            return seller()
        if self is MoneyMovementAffectedParty.BUYER:
            return buyer()
        if self is MoneyMovementAffectedParty.PAYMENT_PROCESSOR:
            return payment_processor()
