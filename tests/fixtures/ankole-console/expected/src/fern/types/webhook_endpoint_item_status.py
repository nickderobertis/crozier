

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WebhookEndpointItemStatus(enum.StrEnum):
    ARMED = "armed"
    ACTIVE = "active"
    FIRED = "fired"
    EXPIRED = "expired"
    CANCELLED = "cancelled"

    def visit(
        self,
        armed: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
        fired: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WebhookEndpointItemStatus.ARMED:
            return armed()
        if self is WebhookEndpointItemStatus.ACTIVE:
            return active()
        if self is WebhookEndpointItemStatus.FIRED:
            return fired()
        if self is WebhookEndpointItemStatus.EXPIRED:
            return expired()
        if self is WebhookEndpointItemStatus.CANCELLED:
            return cancelled()
