

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoMediaOverviewFrameRate(enum.StrEnum):
    FRAME_RATE_UNKNOWN = "FRAME_RATE_UNKNOWN"
    FRAME_RATE_STANDARD = "FRAME_RATE_STANDARD"
    FRAME_RATE_HIGH = "FRAME_RATE_HIGH"
    FRAME_RATE_ULTRA_HIGH = "FRAME_RATE_ULTRA_HIGH"

    def visit(
        self,
        frame_rate_unknown: typing.Callable[[], T_Result],
        frame_rate_standard: typing.Callable[[], T_Result],
        frame_rate_high: typing.Callable[[], T_Result],
        frame_rate_ultra_high: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoMediaOverviewFrameRate.FRAME_RATE_UNKNOWN:
            return frame_rate_unknown()
        if self is VideoMediaOverviewFrameRate.FRAME_RATE_STANDARD:
            return frame_rate_standard()
        if self is VideoMediaOverviewFrameRate.FRAME_RATE_HIGH:
            return frame_rate_high()
        if self is VideoMediaOverviewFrameRate.FRAME_RATE_ULTRA_HIGH:
            return frame_rate_ultra_high()
