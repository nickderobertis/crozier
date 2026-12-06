

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeResponseCreateParamsModalitiesItem(enum.StrEnum):
    TEXT = "text"
    AUDIO = "audio"

    def visit(self, text: typing.Callable[[], T_Result], audio: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeResponseCreateParamsModalitiesItem.TEXT:
            return text()
        if self is RealtimeResponseCreateParamsModalitiesItem.AUDIO:
            return audio()
