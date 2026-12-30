

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoVideoStreamInfoVideoStreamFlip(enum.StrEnum):
    """
    Should the video be mirrored horizontally / vertically? When rotation and flip both are present for a video, it is assumed that the flip is applied first, and then the rotation.
    """

    FLIP_NONE = "FLIP_NONE"
    FLIP_HORIZONTAL = "FLIP_HORIZONTAL"
    FLIP_VERTICAL = "FLIP_VERTICAL"

    def visit(
        self,
        flip_none: typing.Callable[[], T_Result],
        flip_horizontal: typing.Callable[[], T_Result],
        flip_vertical: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoVideoStreamInfoVideoStreamFlip.FLIP_NONE:
            return flip_none()
        if self is VideoVideoStreamInfoVideoStreamFlip.FLIP_HORIZONTAL:
            return flip_horizontal()
        if self is VideoVideoStreamInfoVideoStreamFlip.FLIP_VERTICAL:
            return flip_vertical()
