

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WebhookCautionStatusChangedEventDataStatus(enum.StrEnum):
    """
    New deposit status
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
        if self is WebhookCautionStatusChangedEventDataStatus.PENDING:
            return pending()
        if self is WebhookCautionStatusChangedEventDataStatus.INCOMPLETE:
            return incomplete()
        if self is WebhookCautionStatusChangedEventDataStatus.ACTIVE:
            return active()
        if self is WebhookCautionStatusChangedEventDataStatus.PROCESSING:
            return processing()
        if self is WebhookCautionStatusChangedEventDataStatus.CAPTURED:
            return captured()
        if self is WebhookCautionStatusChangedEventDataStatus.CLOSE:
            return close()
        if self is WebhookCautionStatusChangedEventDataStatus.CANCELLED:
            return cancelled()
        if self is WebhookCautionStatusChangedEventDataStatus.PAYMENT_ISSUE:
            return payment_issue()
        if self is WebhookCautionStatusChangedEventDataStatus.CAPTURE_ISSUE:
            return capture_issue()
