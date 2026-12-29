

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class WebhooksGetDeliveriesResponseDataItemEventType(enum.StrEnum):
    """
    Event type delivered
    """

    RENTAL_OPERATOR_LINKED = "rental_operator.linked"
    CAUTION_STATUS_CHANGED = "caution.status_changed"
    CAUTION_ACTIVATED = "caution.activated"
    CAUTION_CAPTURED = "caution.captured"
    CAUTION_EXPIRED = "caution.expired"
    CAUTION_CANCELLED = "caution.cancelled"

    def visit(
        self,
        rental_operator_linked: typing.Callable[[], T_Result],
        caution_status_changed: typing.Callable[[], T_Result],
        caution_activated: typing.Callable[[], T_Result],
        caution_captured: typing.Callable[[], T_Result],
        caution_expired: typing.Callable[[], T_Result],
        caution_cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WebhooksGetDeliveriesResponseDataItemEventType.RENTAL_OPERATOR_LINKED:
            return rental_operator_linked()
        if self is WebhooksGetDeliveriesResponseDataItemEventType.CAUTION_STATUS_CHANGED:
            return caution_status_changed()
        if self is WebhooksGetDeliveriesResponseDataItemEventType.CAUTION_ACTIVATED:
            return caution_activated()
        if self is WebhooksGetDeliveriesResponseDataItemEventType.CAUTION_CAPTURED:
            return caution_captured()
        if self is WebhooksGetDeliveriesResponseDataItemEventType.CAUTION_EXPIRED:
            return caution_expired()
        if self is WebhooksGetDeliveriesResponseDataItemEventType.CAUTION_CANCELLED:
            return caution_cancelled()
