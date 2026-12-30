

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoMediaOverviewStereoMode(enum.StrEnum):
    STEREO_MODE_UNKNOWN = "STEREO_MODE_UNKNOWN"
    STEREO_MODE_TWO_D = "STEREO_MODE_TWO_D"
    STEREO_MODE_SIDE_BY_SIDE = "STEREO_MODE_SIDE_BY_SIDE"
    STEREO_MODE_TOP_BOTTOM = "STEREO_MODE_TOP_BOTTOM"

    def visit(
        self,
        stereo_mode_unknown: typing.Callable[[], T_Result],
        stereo_mode_two_d: typing.Callable[[], T_Result],
        stereo_mode_side_by_side: typing.Callable[[], T_Result],
        stereo_mode_top_bottom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoMediaOverviewStereoMode.STEREO_MODE_UNKNOWN:
            return stereo_mode_unknown()
        if self is VideoMediaOverviewStereoMode.STEREO_MODE_TWO_D:
            return stereo_mode_two_d()
        if self is VideoMediaOverviewStereoMode.STEREO_MODE_SIDE_BY_SIDE:
            return stereo_mode_side_by_side()
        if self is VideoMediaOverviewStereoMode.STEREO_MODE_TOP_BOTTOM:
            return stereo_mode_top_bottom()
