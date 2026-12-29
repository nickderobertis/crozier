

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VoiceActivityType(enum.StrEnum):
    """
    The type of the voice activity signal.
    """

    TYPE_UNSPECIFIED = "TYPE_UNSPECIFIED"
    ACTIVITY_START = "ACTIVITY_START"
    ACTIVITY_END = "ACTIVITY_END"

    def visit(
        self,
        type_unspecified: typing.Callable[[], T_Result],
        activity_start: typing.Callable[[], T_Result],
        activity_end: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VoiceActivityType.TYPE_UNSPECIFIED:
            return type_unspecified()
        if self is VoiceActivityType.ACTIVITY_START:
            return activity_start()
        if self is VoiceActivityType.ACTIVITY_END:
            return activity_end()
