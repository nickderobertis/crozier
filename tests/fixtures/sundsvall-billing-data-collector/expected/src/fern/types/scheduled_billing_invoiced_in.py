

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScheduledBillingInvoicedIn(enum.StrEnum):
    """
    Direction of invoicing on the contract — used to detect ADVANCE↔ARREARS switches mid-contract.
    """

    ADVANCE = "ADVANCE"
    ARREARS = "ARREARS"

    def visit(self, advance: typing.Callable[[], T_Result], arrears: typing.Callable[[], T_Result]) -> T_Result:
        if self is ScheduledBillingInvoicedIn.ADVANCE:
            return advance()
        if self is ScheduledBillingInvoicedIn.ARREARS:
            return arrears()
