

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PaymentStatus(enum.StrEnum):
    EXPIRED = "expired"
    NONE = "none"
    OUTSTANDING = "outstanding"
    PAID = "paid"
    PARTIALLY_PAID = "partially_paid"

    def visit(
        self,
        expired: typing.Callable[[], T_Result],
        none: typing.Callable[[], T_Result],
        outstanding: typing.Callable[[], T_Result],
        paid: typing.Callable[[], T_Result],
        partially_paid: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PaymentStatus.EXPIRED:
            return expired()
        if self is PaymentStatus.NONE:
            return none()
        if self is PaymentStatus.OUTSTANDING:
            return outstanding()
        if self is PaymentStatus.PAID:
            return paid()
        if self is PaymentStatus.PARTIALLY_PAID:
            return partially_paid()
