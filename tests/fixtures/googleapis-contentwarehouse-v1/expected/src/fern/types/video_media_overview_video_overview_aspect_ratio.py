

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoMediaOverviewVideoOverviewAspectRatio(enum.StrEnum):
    ASPECT_RATIO_UNKNOWN = "ASPECT_RATIO_UNKNOWN"
    ASPECT_RATIO11 = "ASPECT_RATIO_1_1"
    ASPECT_RATIO32 = "ASPECT_RATIO_3_2"
    ASPECT_RATIO43 = "ASPECT_RATIO_4_3"
    ASPECT_RATIO169 = "ASPECT_RATIO_16_9"

    def visit(
        self,
        aspect_ratio_unknown: typing.Callable[[], T_Result],
        aspect_ratio11: typing.Callable[[], T_Result],
        aspect_ratio32: typing.Callable[[], T_Result],
        aspect_ratio43: typing.Callable[[], T_Result],
        aspect_ratio169: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoMediaOverviewVideoOverviewAspectRatio.ASPECT_RATIO_UNKNOWN:
            return aspect_ratio_unknown()
        if self is VideoMediaOverviewVideoOverviewAspectRatio.ASPECT_RATIO11:
            return aspect_ratio11()
        if self is VideoMediaOverviewVideoOverviewAspectRatio.ASPECT_RATIO32:
            return aspect_ratio32()
        if self is VideoMediaOverviewVideoOverviewAspectRatio.ASPECT_RATIO43:
            return aspect_ratio43()
        if self is VideoMediaOverviewVideoOverviewAspectRatio.ASPECT_RATIO169:
            return aspect_ratio169()
