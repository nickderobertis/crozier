

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PaymentStatusSpending(enum.StrEnum):
    ALL = "all"
    PAID = "paid"
    UNPAID = "unpaid"

    def visit(
        self,
        all_: typing.Callable[[], T_Result],
        paid: typing.Callable[[], T_Result],
        unpaid: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PaymentStatusSpending.ALL:
            return all_()
        if self is PaymentStatusSpending.PAID:
            return paid()
        if self is PaymentStatusSpending.UNPAID:
            return unpaid()
