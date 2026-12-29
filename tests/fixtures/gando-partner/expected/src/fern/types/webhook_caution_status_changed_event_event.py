

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WebhookCautionStatusChangedEventEvent(enum.StrEnum):
    """
    Webhook event name. Reflects the most specific subscribed event matched by this transition.
    """

    CAUTION_STATUS_CHANGED = "caution.status_changed"
    CAUTION_ACTIVATED = "caution.activated"
    CAUTION_CAPTURED = "caution.captured"
    CAUTION_EXPIRED = "caution.expired"
    CAUTION_CANCELLED = "caution.cancelled"

    def visit(
        self,
        caution_status_changed: typing.Callable[[], T_Result],
        caution_activated: typing.Callable[[], T_Result],
        caution_captured: typing.Callable[[], T_Result],
        caution_expired: typing.Callable[[], T_Result],
        caution_cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WebhookCautionStatusChangedEventEvent.CAUTION_STATUS_CHANGED:
            return caution_status_changed()
        if self is WebhookCautionStatusChangedEventEvent.CAUTION_ACTIVATED:
            return caution_activated()
        if self is WebhookCautionStatusChangedEventEvent.CAUTION_CAPTURED:
            return caution_captured()
        if self is WebhookCautionStatusChangedEventEvent.CAUTION_EXPIRED:
            return caution_expired()
        if self is WebhookCautionStatusChangedEventEvent.CAUTION_CANCELLED:
            return caution_cancelled()
