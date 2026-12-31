

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TeamworkConversationIdentityType(enum.StrEnum):
    TEAM = "team"
    CHANNEL = "channel"
    CHAT = "chat"
    UNKNOWN_FUTURE_VALUE = "unknownFutureValue"

    def visit(
        self,
        team: typing.Callable[[], T_Result],
        channel: typing.Callable[[], T_Result],
        chat: typing.Callable[[], T_Result],
        unknown_future_value: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TeamworkConversationIdentityType.TEAM:
            return team()
        if self is TeamworkConversationIdentityType.CHANNEL:
            return channel()
        if self is TeamworkConversationIdentityType.CHAT:
            return chat()
        if self is TeamworkConversationIdentityType.UNKNOWN_FUTURE_VALUE:
            return unknown_future_value()
