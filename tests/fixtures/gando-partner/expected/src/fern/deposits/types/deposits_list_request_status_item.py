

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DepositsListRequestStatusItem(enum.StrEnum):
    """
    Status of the caution: pending (waiting for next step), incomplete (client journey not finished), active (payment authorized), processing (being processed), captured (payment captured), close (caution closed by natural expiration / end of contract), cancelled (caution cancelled manually before activation or while active), payment_issue (payment issue at fee payment), capture_issue (capture/recovery issue)
    """

    PENDING = "pending"
    INCOMPLETE = "incomplete"
    ACTIVE = "active"
    PROCESSING = "processing"
    CAPTURED = "captured"
    CLOSE = "close"
    CANCELLED = "cancelled"
    PAYMENT_ISSUE = "payment_issue"
    CAPTURE_ISSUE = "capture_issue"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        incomplete: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
        processing: typing.Callable[[], T_Result],
        captured: typing.Callable[[], T_Result],
        close: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        payment_issue: typing.Callable[[], T_Result],
        capture_issue: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DepositsListRequestStatusItem.PENDING:
            return pending()
        if self is DepositsListRequestStatusItem.INCOMPLETE:
            return incomplete()
        if self is DepositsListRequestStatusItem.ACTIVE:
            return active()
        if self is DepositsListRequestStatusItem.PROCESSING:
            return processing()
        if self is DepositsListRequestStatusItem.CAPTURED:
            return captured()
        if self is DepositsListRequestStatusItem.CLOSE:
            return close()
        if self is DepositsListRequestStatusItem.CANCELLED:
            return cancelled()
        if self is DepositsListRequestStatusItem.PAYMENT_ISSUE:
            return payment_issue()
        if self is DepositsListRequestStatusItem.CAPTURE_ISSUE:
            return capture_issue()
