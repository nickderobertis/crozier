

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LightningWalletIntentPaymentRequestsItemState(enum.StrEnum):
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
        if self is LightningWalletIntentPaymentRequestsItemState.OPEN:
            return open()
        if self is LightningWalletIntentPaymentRequestsItemState.ACCEPTED:
            return accepted()
        if self is LightningWalletIntentPaymentRequestsItemState.SETTLED:
            return settled()
        if self is LightningWalletIntentPaymentRequestsItemState.CANCELED:
            return canceled()
        if self is LightningWalletIntentPaymentRequestsItemState.EXPIRED:
            return expired()
