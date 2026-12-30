

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class WebhooksListResponseDataItemEventsItem(enum.StrEnum):
    """
    Partner webhook event types. `rental_operator.linked` fires when a rental operator account is linked to your partner via connect. The five caution events mirror rental-operator webhooks: `caution.status_changed` is the wildcard delivered for every status transition; `caution.activated` (-> active), `caution.captured` (-> captured), `caution.expired` (-> close, natural end of contract), `caution.cancelled` (-> cancelled, manual cancellation) are the specific events. When an endpoint subscribes to both the wildcard and a specific event, the most specific subscribed event wins for that transition (single delivery per endpoint).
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
        if self is WebhooksListResponseDataItemEventsItem.RENTAL_OPERATOR_LINKED:
            return rental_operator_linked()
        if self is WebhooksListResponseDataItemEventsItem.CAUTION_STATUS_CHANGED:
            return caution_status_changed()
        if self is WebhooksListResponseDataItemEventsItem.CAUTION_ACTIVATED:
            return caution_activated()
        if self is WebhooksListResponseDataItemEventsItem.CAUTION_CAPTURED:
            return caution_captured()
        if self is WebhooksListResponseDataItemEventsItem.CAUTION_EXPIRED:
            return caution_expired()
        if self is WebhooksListResponseDataItemEventsItem.CAUTION_CANCELLED:
            return caution_cancelled()
