

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsDeviceMediaSessionLogPlaybackState(enum.StrEnum):
    """
    The playback states of the session.
    """

    UNKNOWN_STATE = "UNKNOWN_STATE"
    STOPPED = "STOPPED"
    PAUSED = "PAUSED"
    PLAYING = "PLAYING"
    FAST_FORWARDING = "FAST_FORWARDING"
    REWINDING = "REWINDING"
    BUFFERING = "BUFFERING"
    ERROR = "ERROR"
    CONNECTING = "CONNECTING"
    SKIPPING_TO_PREVIOUS = "SKIPPING_TO_PREVIOUS"
    SKIPPING_TO_NEXT = "SKIPPING_TO_NEXT"
    SKIPPING_TO_QUEUE_ITEM = "SKIPPING_TO_QUEUE_ITEM"

    def visit(
        self,
        unknown_state: typing.Callable[[], T_Result],
        stopped: typing.Callable[[], T_Result],
        paused: typing.Callable[[], T_Result],
        playing: typing.Callable[[], T_Result],
        fast_forwarding: typing.Callable[[], T_Result],
        rewinding: typing.Callable[[], T_Result],
        buffering: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        connecting: typing.Callable[[], T_Result],
        skipping_to_previous: typing.Callable[[], T_Result],
        skipping_to_next: typing.Callable[[], T_Result],
        skipping_to_queue_item: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsDeviceMediaSessionLogPlaybackState.UNKNOWN_STATE:
            return unknown_state()
        if self is AssistantLogsDeviceMediaSessionLogPlaybackState.STOPPED:
            return stopped()
        if self is AssistantLogsDeviceMediaSessionLogPlaybackState.PAUSED:
            return paused()
        if self is AssistantLogsDeviceMediaSessionLogPlaybackState.PLAYING:
            return playing()
        if self is AssistantLogsDeviceMediaSessionLogPlaybackState.FAST_FORWARDING:
            return fast_forwarding()
        if self is AssistantLogsDeviceMediaSessionLogPlaybackState.REWINDING:
            return rewinding()
        if self is AssistantLogsDeviceMediaSessionLogPlaybackState.BUFFERING:
            return buffering()
        if self is AssistantLogsDeviceMediaSessionLogPlaybackState.ERROR:
            return error()
        if self is AssistantLogsDeviceMediaSessionLogPlaybackState.CONNECTING:
            return connecting()
        if self is AssistantLogsDeviceMediaSessionLogPlaybackState.SKIPPING_TO_PREVIOUS:
            return skipping_to_previous()
        if self is AssistantLogsDeviceMediaSessionLogPlaybackState.SKIPPING_TO_NEXT:
            return skipping_to_next()
        if self is AssistantLogsDeviceMediaSessionLogPlaybackState.SKIPPING_TO_QUEUE_ITEM:
            return skipping_to_queue_item()
