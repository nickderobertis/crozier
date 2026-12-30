

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoVideoStreamInfoVideoStreamRotation(enum.StrEnum):
    """
    Is the video rotated ?
    """

    ROTATION_NONE = "ROTATION_NONE"
    ROTATION_OTHER = "ROTATION_OTHER"
    ROTATION_CW90 = "ROTATION_CW_90"
    ROTATION_CCW90 = "ROTATION_CCW_90"
    ROTATION180 = "ROTATION_180"

    def visit(
        self,
        rotation_none: typing.Callable[[], T_Result],
        rotation_other: typing.Callable[[], T_Result],
        rotation_cw90: typing.Callable[[], T_Result],
        rotation_ccw90: typing.Callable[[], T_Result],
        rotation180: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoVideoStreamInfoVideoStreamRotation.ROTATION_NONE:
            return rotation_none()
        if self is VideoVideoStreamInfoVideoStreamRotation.ROTATION_OTHER:
            return rotation_other()
        if self is VideoVideoStreamInfoVideoStreamRotation.ROTATION_CW90:
            return rotation_cw90()
        if self is VideoVideoStreamInfoVideoStreamRotation.ROTATION_CCW90:
            return rotation_ccw90()
        if self is VideoVideoStreamInfoVideoStreamRotation.ROTATION180:
            return rotation180()
