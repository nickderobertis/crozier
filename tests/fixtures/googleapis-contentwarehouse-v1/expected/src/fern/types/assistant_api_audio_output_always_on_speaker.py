

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiAudioOutputAlwaysOnSpeaker(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    NOT_SUPPORTED = "NOT_SUPPORTED"
    SUPPORTED = "SUPPORTED"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        not_supported: typing.Callable[[], T_Result],
        supported: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiAudioOutputAlwaysOnSpeaker.UNKNOWN:
            return unknown()
        if self is AssistantApiAudioOutputAlwaysOnSpeaker.NOT_SUPPORTED:
            return not_supported()
        if self is AssistantApiAudioOutputAlwaysOnSpeaker.SUPPORTED:
            return supported()
