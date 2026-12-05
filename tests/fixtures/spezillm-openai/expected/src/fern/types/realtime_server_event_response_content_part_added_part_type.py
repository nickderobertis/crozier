

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventResponseContentPartAddedPartType(enum.StrEnum):
    """
    The content type ("text", "audio").
    """

    AUDIO = "audio"
    TEXT = "text"

    def visit(self, audio: typing.Callable[[], T_Result], text: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventResponseContentPartAddedPartType.AUDIO:
            return audio()
        if self is RealtimeServerEventResponseContentPartAddedPartType.TEXT:
            return text()
