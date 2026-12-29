

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WebhookCautionStatusChangedEventDataPreviousStatus(enum.StrEnum):
    """
    Previous deposit status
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
        if self is WebhookCautionStatusChangedEventDataPreviousStatus.PENDING:
            return pending()
        if self is WebhookCautionStatusChangedEventDataPreviousStatus.INCOMPLETE:
            return incomplete()
        if self is WebhookCautionStatusChangedEventDataPreviousStatus.ACTIVE:
            return active()
        if self is WebhookCautionStatusChangedEventDataPreviousStatus.PROCESSING:
            return processing()
        if self is WebhookCautionStatusChangedEventDataPreviousStatus.CAPTURED:
            return captured()
        if self is WebhookCautionStatusChangedEventDataPreviousStatus.CLOSE:
            return close()
        if self is WebhookCautionStatusChangedEventDataPreviousStatus.CANCELLED:
            return cancelled()
        if self is WebhookCautionStatusChangedEventDataPreviousStatus.PAYMENT_ISSUE:
            return payment_issue()
        if self is WebhookCautionStatusChangedEventDataPreviousStatus.CAPTURE_ISSUE:
            return capture_issue()
