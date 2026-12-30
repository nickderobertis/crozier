

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoFileSphericalMetadataStereoMode(enum.StrEnum):
    """
    The stereo mode.
    """

    STEREO_MODE_UNKNOWN = "STEREO_MODE_UNKNOWN"
    STEREO_MODE_MONO = "STEREO_MODE_MONO"
    STEREO_MODE_LEFT_RIGHT = "STEREO_MODE_LEFT_RIGHT"
    STEREO_MODE_TOP_BOTTOM = "STEREO_MODE_TOP_BOTTOM"

    def visit(
        self,
        stereo_mode_unknown: typing.Callable[[], T_Result],
        stereo_mode_mono: typing.Callable[[], T_Result],
        stereo_mode_left_right: typing.Callable[[], T_Result],
        stereo_mode_top_bottom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoFileSphericalMetadataStereoMode.STEREO_MODE_UNKNOWN:
            return stereo_mode_unknown()
        if self is VideoFileSphericalMetadataStereoMode.STEREO_MODE_MONO:
            return stereo_mode_mono()
        if self is VideoFileSphericalMetadataStereoMode.STEREO_MODE_LEFT_RIGHT:
            return stereo_mode_left_right()
        if self is VideoFileSphericalMetadataStereoMode.STEREO_MODE_TOP_BOTTOM:
            return stereo_mode_top_bottom()
