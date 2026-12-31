

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChannelLayoutType(enum.StrEnum):
    POST = "post"
    CHAT = "chat"
    UNKNOWN_FUTURE_VALUE = "unknownFutureValue"

    def visit(
        self,
        post: typing.Callable[[], T_Result],
        chat: typing.Callable[[], T_Result],
        unknown_future_value: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ChannelLayoutType.POST:
            return post()
        if self is ChannelLayoutType.CHAT:
            return chat()
        if self is ChannelLayoutType.UNKNOWN_FUTURE_VALUE:
            return unknown_future_value()
