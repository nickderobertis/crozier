

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PayercannotpayIssue(enum.StrEnum):
    PAYER_CANNOT_PAY = "PAYER_CANNOT_PAY"

    def visit(self, payer_cannot_pay: typing.Callable[[], T_Result]) -> T_Result:
        if self is PayercannotpayIssue.PAYER_CANNOT_PAY:
            return payer_cannot_pay()
