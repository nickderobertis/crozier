

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InvoiceBundleLegState(enum.StrEnum):
    OPEN = "open"
    ACCEPTED = "accepted"
    SETTLED = "settled"
    CANCELED = "canceled"
    EXPIRED = "expired"

    def visit(
        self,
        open: typing.Callable[[], T_Result],
        accepted: typing.Callable[[], T_Result],
        settled: typing.Callable[[], T_Result],
        canceled: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InvoiceBundleLegState.OPEN:
            return open()
        if self is InvoiceBundleLegState.ACCEPTED:
            return accepted()
        if self is InvoiceBundleLegState.SETTLED:
            return settled()
        if self is InvoiceBundleLegState.CANCELED:
            return canceled()
        if self is InvoiceBundleLegState.EXPIRED:
            return expired()
