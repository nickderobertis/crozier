

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeResponseModalitiesItem(enum.StrEnum):
    TEXT = "text"
    AUDIO = "audio"

    def visit(self, text: typing.Callable[[], T_Result], audio: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeResponseModalitiesItem.TEXT:
            return text()
        if self is RealtimeResponseModalitiesItem.AUDIO:
            return audio()
