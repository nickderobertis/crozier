

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeSessionVoice(enum.StrEnum):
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
        if self is RealtimeSessionVoice.ALLOY:
            return alloy()
        if self is RealtimeSessionVoice.ASH:
            return ash()
        if self is RealtimeSessionVoice.BALLAD:
            return ballad()
        if self is RealtimeSessionVoice.CORAL:
            return coral()
        if self is RealtimeSessionVoice.ECHO:
            return echo()
        if self is RealtimeSessionVoice.SAGE:
            return sage()
        if self is RealtimeSessionVoice.SHIMMER:
            return shimmer()
        if self is RealtimeSessionVoice.VERSE:
            return verse()
