

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PresenceType(enum.StrEnum):
    AVAILABLE = "available"
    UNAVAILABLE = "unavailable"
    SUBSCRIBE = "subscribe"
    SUBSCRIBED = "subscribed"
    UNSUBSCRIBE = "unsubscribe"
    UNSUBSCRIBED = "unsubscribed"
    ERROR = "error"

    def visit(
        self,
        available: typing.Callable[[], T_Result],
        unavailable: typing.Callable[[], T_Result],
        subscribe: typing.Callable[[], T_Result],
        subscribed: typing.Callable[[], T_Result],
        unsubscribe: typing.Callable[[], T_Result],
        unsubscribed: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PresenceType.AVAILABLE:
            return available()
        if self is PresenceType.UNAVAILABLE:
            return unavailable()
        if self is PresenceType.SUBSCRIBE:
            return subscribe()
        if self is PresenceType.SUBSCRIBED:
            return subscribed()
        if self is PresenceType.UNSUBSCRIBE:
            return unsubscribe()
        if self is PresenceType.UNSUBSCRIBED:
            return unsubscribed()
        if self is PresenceType.ERROR:
            return error()
