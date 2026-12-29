

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetInvoicesRequestStatus(enum.StrEnum):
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
        if self is GetInvoicesRequestStatus.UNPAID:
            return unpaid()
        if self is GetInvoicesRequestStatus.PAID:
            return paid()
        if self is GetInvoicesRequestStatus.SETTLED:
            return settled()
