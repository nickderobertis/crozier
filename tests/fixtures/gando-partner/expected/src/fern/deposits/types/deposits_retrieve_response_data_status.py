

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DepositsRetrieveResponseDataStatus(enum.StrEnum):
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
        if self is DepositsRetrieveResponseDataStatus.PENDING:
            return pending()
        if self is DepositsRetrieveResponseDataStatus.INCOMPLETE:
            return incomplete()
        if self is DepositsRetrieveResponseDataStatus.ACTIVE:
            return active()
        if self is DepositsRetrieveResponseDataStatus.PROCESSING:
            return processing()
        if self is DepositsRetrieveResponseDataStatus.CAPTURED:
            return captured()
        if self is DepositsRetrieveResponseDataStatus.CLOSE:
            return close()
        if self is DepositsRetrieveResponseDataStatus.CANCELLED:
            return cancelled()
        if self is DepositsRetrieveResponseDataStatus.PAYMENT_ISSUE:
            return payment_issue()
        if self is DepositsRetrieveResponseDataStatus.CAPTURE_ISSUE:
            return capture_issue()
