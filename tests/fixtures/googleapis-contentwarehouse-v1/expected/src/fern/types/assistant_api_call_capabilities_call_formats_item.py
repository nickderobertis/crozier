

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiCallCapabilitiesCallFormatsItem(enum.StrEnum):
    UNSPECIFIED_FORMAT = "UNSPECIFIED_FORMAT"
    AUDIO = "AUDIO"
    VIDEO = "VIDEO"
    TEXT = "TEXT"

    def visit(
        self,
        unspecified_format: typing.Callable[[], T_Result],
        audio: typing.Callable[[], T_Result],
        video: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiCallCapabilitiesCallFormatsItem.UNSPECIFIED_FORMAT:
            return unspecified_format()
        if self is AssistantApiCallCapabilitiesCallFormatsItem.AUDIO:
            return audio()
        if self is AssistantApiCallCapabilitiesCallFormatsItem.VIDEO:
            return video()
        if self is AssistantApiCallCapabilitiesCallFormatsItem.TEXT:
            return text()
