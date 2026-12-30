

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoFileColorInfoRange(enum.StrEnum):
    COLOR_RANGE_UNSPECIFIED = "COLOR_RANGE_UNSPECIFIED"
    COLOR_RANGE_MPEG = "COLOR_RANGE_MPEG"
    COLOR_RANGE_JPEG = "COLOR_RANGE_JPEG"

    def visit(
        self,
        color_range_unspecified: typing.Callable[[], T_Result],
        color_range_mpeg: typing.Callable[[], T_Result],
        color_range_jpeg: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoFileColorInfoRange.COLOR_RANGE_UNSPECIFIED:
            return color_range_unspecified()
        if self is VideoFileColorInfoRange.COLOR_RANGE_MPEG:
            return color_range_mpeg()
        if self is VideoFileColorInfoRange.COLOR_RANGE_JPEG:
            return color_range_jpeg()
