

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CastCommandRequestAction(enum.StrEnum):
    PLAY = "play"
    PAUSE = "pause"
    STOP = "stop"
    SEEK = "seek"
    VOLUME_SET = "volume_set"
    VOLUME_MUTE = "volume_mute"
    NEXT = "next"
    PREVIOUS = "previous"

    def visit(
        self,
        play: typing.Callable[[], T_Result],
        pause: typing.Callable[[], T_Result],
        stop: typing.Callable[[], T_Result],
        seek: typing.Callable[[], T_Result],
        volume_set: typing.Callable[[], T_Result],
        volume_mute: typing.Callable[[], T_Result],
        next: typing.Callable[[], T_Result],
        previous: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CastCommandRequestAction.PLAY:
            return play()
        if self is CastCommandRequestAction.PAUSE:
            return pause()
        if self is CastCommandRequestAction.STOP:
            return stop()
        if self is CastCommandRequestAction.SEEK:
            return seek()
        if self is CastCommandRequestAction.VOLUME_SET:
            return volume_set()
        if self is CastCommandRequestAction.VOLUME_MUTE:
            return volume_mute()
        if self is CastCommandRequestAction.NEXT:
            return next()
        if self is CastCommandRequestAction.PREVIOUS:
            return previous()
