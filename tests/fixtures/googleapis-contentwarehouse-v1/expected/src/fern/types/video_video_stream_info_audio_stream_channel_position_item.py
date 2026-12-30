

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoVideoStreamInfoAudioStreamChannelPositionItem(enum.StrEnum):
    CHANNEL_UNKNOWN = "CHANNEL_UNKNOWN"
    CHANNEL_FRONT_LEFT = "CHANNEL_FRONT_LEFT"
    CHANNEL_FRONT_RIGHT = "CHANNEL_FRONT_RIGHT"
    CHANNEL_FRONT_CENTER = "CHANNEL_FRONT_CENTER"
    CHANNEL_LOW_FREQUENCY = "CHANNEL_LOW_FREQUENCY"
    CHANNEL_BACK_LEFT = "CHANNEL_BACK_LEFT"
    CHANNEL_BACK_RIGHT = "CHANNEL_BACK_RIGHT"
    CHANNEL_FRONT_LEFT_OF_CENTER = "CHANNEL_FRONT_LEFT_OF_CENTER"
    CHANNEL_FRONT_RIGHT_OF_CENTER = "CHANNEL_FRONT_RIGHT_OF_CENTER"
    CHANNEL_BACK_CENTER = "CHANNEL_BACK_CENTER"
    CHANNEL_SIDE_LEFT = "CHANNEL_SIDE_LEFT"
    CHANNEL_SIDE_RIGHT = "CHANNEL_SIDE_RIGHT"
    CHANNEL_TOP_CENTER = "CHANNEL_TOP_CENTER"
    CHANNEL_TOP_FRONT_LEFT = "CHANNEL_TOP_FRONT_LEFT"
    CHANNEL_TOP_FRONT_CENTER = "CHANNEL_TOP_FRONT_CENTER"
    CHANNEL_TOP_FRONT_RIGHT = "CHANNEL_TOP_FRONT_RIGHT"
    CHANNEL_TOP_BACK_LEFT = "CHANNEL_TOP_BACK_LEFT"
    CHANNEL_TOP_BACK_CENTER = "CHANNEL_TOP_BACK_CENTER"
    CHANNEL_TOP_BACK_RIGHT = "CHANNEL_TOP_BACK_RIGHT"
    CHANNEL_STEREO_LEFT = "CHANNEL_STEREO_LEFT"
    CHANNEL_STEREO_RIGHT = "CHANNEL_STEREO_RIGHT"
    CHANNEL_WIDE_LEFT = "CHANNEL_WIDE_LEFT"
    CHANNEL_WIDE_RIGHT = "CHANNEL_WIDE_RIGHT"
    CHANNEL_SURROUND_DIRECT_LEFT = "CHANNEL_SURROUND_DIRECT_LEFT"
    CHANNEL_SURROUND_DIRECT_RIGHT = "CHANNEL_SURROUND_DIRECT_RIGHT"
    CHANNEL_LOW_FREQUENCY2 = "CHANNEL_LOW_FREQUENCY_2"

    def visit(
        self,
        channel_unknown: typing.Callable[[], T_Result],
        channel_front_left: typing.Callable[[], T_Result],
        channel_front_right: typing.Callable[[], T_Result],
        channel_front_center: typing.Callable[[], T_Result],
        channel_low_frequency: typing.Callable[[], T_Result],
        channel_back_left: typing.Callable[[], T_Result],
        channel_back_right: typing.Callable[[], T_Result],
        channel_front_left_of_center: typing.Callable[[], T_Result],
        channel_front_right_of_center: typing.Callable[[], T_Result],
        channel_back_center: typing.Callable[[], T_Result],
        channel_side_left: typing.Callable[[], T_Result],
        channel_side_right: typing.Callable[[], T_Result],
        channel_top_center: typing.Callable[[], T_Result],
        channel_top_front_left: typing.Callable[[], T_Result],
        channel_top_front_center: typing.Callable[[], T_Result],
        channel_top_front_right: typing.Callable[[], T_Result],
        channel_top_back_left: typing.Callable[[], T_Result],
        channel_top_back_center: typing.Callable[[], T_Result],
        channel_top_back_right: typing.Callable[[], T_Result],
        channel_stereo_left: typing.Callable[[], T_Result],
        channel_stereo_right: typing.Callable[[], T_Result],
        channel_wide_left: typing.Callable[[], T_Result],
        channel_wide_right: typing.Callable[[], T_Result],
        channel_surround_direct_left: typing.Callable[[], T_Result],
        channel_surround_direct_right: typing.Callable[[], T_Result],
        channel_low_frequency2: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_UNKNOWN:
            return channel_unknown()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_FRONT_LEFT:
            return channel_front_left()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_FRONT_RIGHT:
            return channel_front_right()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_FRONT_CENTER:
            return channel_front_center()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_LOW_FREQUENCY:
            return channel_low_frequency()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_BACK_LEFT:
            return channel_back_left()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_BACK_RIGHT:
            return channel_back_right()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_FRONT_LEFT_OF_CENTER:
            return channel_front_left_of_center()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_FRONT_RIGHT_OF_CENTER:
            return channel_front_right_of_center()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_BACK_CENTER:
            return channel_back_center()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_SIDE_LEFT:
            return channel_side_left()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_SIDE_RIGHT:
            return channel_side_right()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_TOP_CENTER:
            return channel_top_center()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_TOP_FRONT_LEFT:
            return channel_top_front_left()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_TOP_FRONT_CENTER:
            return channel_top_front_center()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_TOP_FRONT_RIGHT:
            return channel_top_front_right()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_TOP_BACK_LEFT:
            return channel_top_back_left()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_TOP_BACK_CENTER:
            return channel_top_back_center()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_TOP_BACK_RIGHT:
            return channel_top_back_right()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_STEREO_LEFT:
            return channel_stereo_left()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_STEREO_RIGHT:
            return channel_stereo_right()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_WIDE_LEFT:
            return channel_wide_left()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_WIDE_RIGHT:
            return channel_wide_right()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_SURROUND_DIRECT_LEFT:
            return channel_surround_direct_left()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_SURROUND_DIRECT_RIGHT:
            return channel_surround_direct_right()
        if self is VideoVideoStreamInfoAudioStreamChannelPositionItem.CHANNEL_LOW_FREQUENCY2:
            return channel_low_frequency2()
