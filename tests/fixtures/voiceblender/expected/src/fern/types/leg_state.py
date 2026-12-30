

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LegState(enum.StrEnum):
    """
    Leg state
    """

    RINGING = "ringing"
    EARLY_MEDIA = "early_media"
    CONNECTED = "connected"
    HELD = "held"
    HUNG_UP = "hung_up"

    def visit(
        self,
        ringing: typing.Callable[[], T_Result],
        early_media: typing.Callable[[], T_Result],
        connected: typing.Callable[[], T_Result],
        held: typing.Callable[[], T_Result],
        hung_up: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LegState.RINGING:
            return ringing()
        if self is LegState.EARLY_MEDIA:
            return early_media()
        if self is LegState.CONNECTED:
            return connected()
        if self is LegState.HELD:
            return held()
        if self is LegState.HUNG_UP:
            return hung_up()
