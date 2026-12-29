

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InvoiceStatus(enum.StrEnum):
    """
    `settled` is only applicable to credit notes. These are usually created if
    domains have been
    """

    UNPAID = "unpaid"
    PAID = "paid"
    SETTLED = "settled"

    def visit(
        self,
        unpaid: typing.Callable[[], T_Result],
        paid: typing.Callable[[], T_Result],
        settled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InvoiceStatus.UNPAID:
            return unpaid()
        if self is InvoiceStatus.PAID:
            return paid()
        if self is InvoiceStatus.SETTLED:
            return settled()
