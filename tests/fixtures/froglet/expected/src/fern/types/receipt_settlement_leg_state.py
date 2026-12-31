

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReceiptSettlementLegState(enum.StrEnum):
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
        if self is ReceiptSettlementLegState.OPEN:
            return open()
        if self is ReceiptSettlementLegState.ACCEPTED:
            return accepted()
        if self is ReceiptSettlementLegState.SETTLED:
            return settled()
        if self is ReceiptSettlementLegState.CANCELED:
            return canceled()
        if self is ReceiptSettlementLegState.EXPIRED:
            return expired()
