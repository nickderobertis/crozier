

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeResponseVoice(enum.StrEnum):
    """
    The voice the model used to respond.
    Current voice options are `alloy`, `ash`, `ballad`, `coral`, `echo` `sage`,
    `shimmer` and `verse`.
    """

    ALLOY = "alloy"
    ASH = "ash"
    BALLAD = "ballad"
    CORAL = "coral"
    ECHO = "echo"
    SAGE = "sage"
    SHIMMER = "shimmer"
    VERSE = "verse"

    def visit(
        self,
        alloy: typing.Callable[[], T_Result],
        ash: typing.Callable[[], T_Result],
        ballad: typing.Callable[[], T_Result],
        coral: typing.Callable[[], T_Result],
        echo: typing.Callable[[], T_Result],
        sage: typing.Callable[[], T_Result],
        shimmer: typing.Callable[[], T_Result],
        verse: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RealtimeResponseVoice.ALLOY:
            return alloy()
        if self is RealtimeResponseVoice.ASH:
            return ash()
        if self is RealtimeResponseVoice.BALLAD:
            return ballad()
        if self is RealtimeResponseVoice.CORAL:
            return coral()
        if self is RealtimeResponseVoice.ECHO:
            return echo()
        if self is RealtimeResponseVoice.SAGE:
            return sage()
        if self is RealtimeResponseVoice.SHIMMER:
            return shimmer()
        if self is RealtimeResponseVoice.VERSE:
            return verse()
