

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiCallCapabilitiesCallMediumsItem(enum.StrEnum):
    UNSPECIFIED_MEDIUM = "UNSPECIFIED_MEDIUM"
    PSTN = "PSTN"
    VOIP = "VOIP"
    EMAIL = "EMAIL"
    ONLINE_CHAT = "ONLINE_CHAT"
    TEXT_MESSAGING = "TEXT_MESSAGING"
    MESSAGE = "MESSAGE"

    def visit(
        self,
        unspecified_medium: typing.Callable[[], T_Result],
        pstn: typing.Callable[[], T_Result],
        voip: typing.Callable[[], T_Result],
        email: typing.Callable[[], T_Result],
        online_chat: typing.Callable[[], T_Result],
        text_messaging: typing.Callable[[], T_Result],
        message: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiCallCapabilitiesCallMediumsItem.UNSPECIFIED_MEDIUM:
            return unspecified_medium()
        if self is AssistantApiCallCapabilitiesCallMediumsItem.PSTN:
            return pstn()
        if self is AssistantApiCallCapabilitiesCallMediumsItem.VOIP:
            return voip()
        if self is AssistantApiCallCapabilitiesCallMediumsItem.EMAIL:
            return email()
        if self is AssistantApiCallCapabilitiesCallMediumsItem.ONLINE_CHAT:
            return online_chat()
        if self is AssistantApiCallCapabilitiesCallMediumsItem.TEXT_MESSAGING:
            return text_messaging()
        if self is AssistantApiCallCapabilitiesCallMediumsItem.MESSAGE:
            return message()
