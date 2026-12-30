

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsDeviceMediaSessionLogSupportedTransportControlItem(enum.StrEnum):
    UNKNOWN_COMMAND = "UNKNOWN_COMMAND"
    PLAY_FROM_SEARCH = "PLAY_FROM_SEARCH"
    PLAY_FROM_URI = "PLAY_FROM_URI"
    SEND_CUSTOM_ACTION = "SEND_CUSTOM_ACTION"
    SKIP_TO_NEXT = "SKIP_TO_NEXT"
    SKIP_TO_PREVIOUS = "SKIP_TO_PREVIOUS"
    PLAY = "PLAY"
    PAUSE = "PAUSE"
    STOP = "STOP"
    SET_RATING = "SET_RATING"
    SEEK_TO = "SEEK_TO"
    SHUFFLE = "SHUFFLE"
    REWIND = "REWIND"
    FAST_FORWARD = "FAST_FORWARD"
    SKIP_TO_QUEUE_ITEM = "SKIP_TO_QUEUE_ITEM"
    SET_REPEAT_MODE = "SET_REPEAT_MODE"
    SET_CAPTIONING_ENABLED = "SET_CAPTIONING_ENABLED"

    def visit(
        self,
        unknown_command: typing.Callable[[], T_Result],
        play_from_search: typing.Callable[[], T_Result],
        play_from_uri: typing.Callable[[], T_Result],
        send_custom_action: typing.Callable[[], T_Result],
        skip_to_next: typing.Callable[[], T_Result],
        skip_to_previous: typing.Callable[[], T_Result],
        play: typing.Callable[[], T_Result],
        pause: typing.Callable[[], T_Result],
        stop: typing.Callable[[], T_Result],
        set_rating: typing.Callable[[], T_Result],
        seek_to: typing.Callable[[], T_Result],
        shuffle: typing.Callable[[], T_Result],
        rewind: typing.Callable[[], T_Result],
        fast_forward: typing.Callable[[], T_Result],
        skip_to_queue_item: typing.Callable[[], T_Result],
        set_repeat_mode: typing.Callable[[], T_Result],
        set_captioning_enabled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsDeviceMediaSessionLogSupportedTransportControlItem.UNKNOWN_COMMAND:
            return unknown_command()
        if self is AssistantLogsDeviceMediaSessionLogSupportedTransportControlItem.PLAY_FROM_SEARCH:
            return play_from_search()
        if self is AssistantLogsDeviceMediaSessionLogSupportedTransportControlItem.PLAY_FROM_URI:
            return play_from_uri()
        if self is AssistantLogsDeviceMediaSessionLogSupportedTransportControlItem.SEND_CUSTOM_ACTION:
            return send_custom_action()
        if self is AssistantLogsDeviceMediaSessionLogSupportedTransportControlItem.SKIP_TO_NEXT:
            return skip_to_next()
        if self is AssistantLogsDeviceMediaSessionLogSupportedTransportControlItem.SKIP_TO_PREVIOUS:
            return skip_to_previous()
        if self is AssistantLogsDeviceMediaSessionLogSupportedTransportControlItem.PLAY:
            return play()
        if self is AssistantLogsDeviceMediaSessionLogSupportedTransportControlItem.PAUSE:
            return pause()
        if self is AssistantLogsDeviceMediaSessionLogSupportedTransportControlItem.STOP:
            return stop()
        if self is AssistantLogsDeviceMediaSessionLogSupportedTransportControlItem.SET_RATING:
            return set_rating()
        if self is AssistantLogsDeviceMediaSessionLogSupportedTransportControlItem.SEEK_TO:
            return seek_to()
        if self is AssistantLogsDeviceMediaSessionLogSupportedTransportControlItem.SHUFFLE:
            return shuffle()
        if self is AssistantLogsDeviceMediaSessionLogSupportedTransportControlItem.REWIND:
            return rewind()
        if self is AssistantLogsDeviceMediaSessionLogSupportedTransportControlItem.FAST_FORWARD:
            return fast_forward()
        if self is AssistantLogsDeviceMediaSessionLogSupportedTransportControlItem.SKIP_TO_QUEUE_ITEM:
            return skip_to_queue_item()
        if self is AssistantLogsDeviceMediaSessionLogSupportedTransportControlItem.SET_REPEAT_MODE:
            return set_repeat_mode()
        if self is AssistantLogsDeviceMediaSessionLogSupportedTransportControlItem.SET_CAPTIONING_ENABLED:
            return set_captioning_enabled()
