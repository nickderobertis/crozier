

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoMediaOverviewVideoOverviewResolution(enum.StrEnum):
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
        if self is VideoMediaOverviewVideoOverviewResolution.RESOLUTION_UNKNOWN:
            return resolution_unknown()
        if self is VideoMediaOverviewVideoOverviewResolution.RESOLUTION_ULTRA_LOW:
            return resolution_ultra_low()
        if self is VideoMediaOverviewVideoOverviewResolution.RESOLUTION_LOW:
            return resolution_low()
        if self is VideoMediaOverviewVideoOverviewResolution.RESOLUTION_SD:
            return resolution_sd()
        if self is VideoMediaOverviewVideoOverviewResolution.RESOLUTION720P:
            return resolution720p()
        if self is VideoMediaOverviewVideoOverviewResolution.RESOLUTION1080P:
            return resolution1080p()
        if self is VideoMediaOverviewVideoOverviewResolution.RESOLUTION2K:
            return resolution2k()
        if self is VideoMediaOverviewVideoOverviewResolution.RESOLUTION4K:
            return resolution4k()
        if self is VideoMediaOverviewVideoOverviewResolution.RESOLUTION8K:
            return resolution8k()
