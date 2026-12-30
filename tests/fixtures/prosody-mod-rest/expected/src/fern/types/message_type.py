

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MessageType(enum.StrEnum):
    CHAT = "chat"
    ERROR = "error"
    GROUPCHAT = "groupchat"
    HEADLINE = "headline"
    NORMAL = "normal"

    def visit(
        self,
        chat: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        groupchat: typing.Callable[[], T_Result],
        headline: typing.Callable[[], T_Result],
        normal: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MessageType.CHAT:
            return chat()
        if self is MessageType.ERROR:
            return error()
        if self is MessageType.GROUPCHAT:
            return groupchat()
        if self is MessageType.HEADLINE:
            return headline()
        if self is MessageType.NORMAL:
            return normal()
