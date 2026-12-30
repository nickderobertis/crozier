

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoMediaOverviewResolution(enum.StrEnum):
    """
    The resolution for a video takes into account the displayed video size, and takes into account the orientation. For example: - A 1920x1080 video will have ORIENTATION_LANDSCAPE and RESOLUTION_1080P - A 1080x1920 video will have ORIENTATION_PORTRAIT and RESOLUTION_1080P - A 1080x1080 video will have ORIENTATION_LANDSCAPE and RESOLUTION_1080P
    """

    RESOLUTION_UNKNOWN = "RESOLUTION_UNKNOWN"
    RESOLUTION_ULTRA_LOW = "RESOLUTION_ULTRA_LOW"
    RESOLUTION_LOW = "RESOLUTION_LOW"
    RESOLUTION_SD = "RESOLUTION_SD"
    RESOLUTION720P = "RESOLUTION_720P"
    RESOLUTION1080P = "RESOLUTION_1080P"
    RESOLUTION2K = "RESOLUTION_2K"
    RESOLUTION4K = "RESOLUTION_4K"
    RESOLUTION8K = "RESOLUTION_8K"

    def visit(
        self,
        resolution_unknown: typing.Callable[[], T_Result],
        resolution_ultra_low: typing.Callable[[], T_Result],
        resolution_low: typing.Callable[[], T_Result],
        resolution_sd: typing.Callable[[], T_Result],
        resolution720p: typing.Callable[[], T_Result],
        resolution1080p: typing.Callable[[], T_Result],
        resolution2k: typing.Callable[[], T_Result],
        resolution4k: typing.Callable[[], T_Result],
        resolution8k: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoMediaOverviewResolution.RESOLUTION_UNKNOWN:
            return resolution_unknown()
        if self is VideoMediaOverviewResolution.RESOLUTION_ULTRA_LOW:
            return resolution_ultra_low()
        if self is VideoMediaOverviewResolution.RESOLUTION_LOW:
            return resolution_low()
        if self is VideoMediaOverviewResolution.RESOLUTION_SD:
            return resolution_sd()
        if self is VideoMediaOverviewResolution.RESOLUTION720P:
            return resolution720p()
        if self is VideoMediaOverviewResolution.RESOLUTION1080P:
            return resolution1080p()
        if self is VideoMediaOverviewResolution.RESOLUTION2K:
            return resolution2k()
        if self is VideoMediaOverviewResolution.RESOLUTION4K:
            return resolution4k()
        if self is VideoMediaOverviewResolution.RESOLUTION8K:
            return resolution8k()
