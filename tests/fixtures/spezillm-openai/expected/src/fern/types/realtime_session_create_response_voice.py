

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeSessionCreateResponseVoice(enum.StrEnum):
    """
    The voice the model uses to respond. Voice cannot be changed during the
    session once the model has responded with audio at least once. Current
    voice options are `alloy`, `ash`, `ballad`, `coral`, `echo` `sage`,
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
        if self is RealtimeSessionCreateResponseVoice.ALLOY:
            return alloy()
        if self is RealtimeSessionCreateResponseVoice.ASH:
            return ash()
        if self is RealtimeSessionCreateResponseVoice.BALLAD:
            return ballad()
        if self is RealtimeSessionCreateResponseVoice.CORAL:
            return coral()
        if self is RealtimeSessionCreateResponseVoice.ECHO:
            return echo()
        if self is RealtimeSessionCreateResponseVoice.SAGE:
            return sage()
        if self is RealtimeSessionCreateResponseVoice.SHIMMER:
            return shimmer()
        if self is RealtimeSessionCreateResponseVoice.VERSE:
            return verse()
