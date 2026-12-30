

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Type(enum.StrEnum):
    """
    Stanza type
    """

    CHAT = "chat"
    NORMAL = "normal"
    HEADLINE = "headline"
    GROUPCHAT = "groupchat"
    GET = "get"
    SET = "set"
    RESULT = "result"
    AVAILABLE = "available"
    UNAVAILABLE = "unavailable"
    SUBSCRIBE = "subscribe"
    SUBSCRIBED = "subscribed"
    UNSUBSCRIBE = "unsubscribe"
    UNSUBSCRIBED = "unsubscribed"

    def visit(
        self,
        chat: typing.Callable[[], T_Result],
        normal: typing.Callable[[], T_Result],
        headline: typing.Callable[[], T_Result],
        groupchat: typing.Callable[[], T_Result],
        get: typing.Callable[[], T_Result],
        set_: typing.Callable[[], T_Result],
        result: typing.Callable[[], T_Result],
        available: typing.Callable[[], T_Result],
        unavailable: typing.Callable[[], T_Result],
        subscribe: typing.Callable[[], T_Result],
        subscribed: typing.Callable[[], T_Result],
        unsubscribe: typing.Callable[[], T_Result],
        unsubscribed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Type.CHAT:
            return chat()
        if self is Type.NORMAL:
            return normal()
        if self is Type.HEADLINE:
            return headline()
        if self is Type.GROUPCHAT:
            return groupchat()
        if self is Type.GET:
            return get()
        if self is Type.SET:
            return set_()
        if self is Type.RESULT:
            return result()
        if self is Type.AVAILABLE:
            return available()
        if self is Type.UNAVAILABLE:
            return unavailable()
        if self is Type.SUBSCRIBE:
            return subscribe()
        if self is Type.SUBSCRIBED:
            return subscribed()
        if self is Type.UNSUBSCRIBE:
            return unsubscribe()
        if self is Type.UNSUBSCRIBED:
            return unsubscribed()
