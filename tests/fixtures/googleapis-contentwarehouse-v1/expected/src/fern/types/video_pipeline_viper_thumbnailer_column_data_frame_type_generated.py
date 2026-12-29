

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoPipelineViperThumbnailerColumnDataFrameTypeGenerated(enum.StrEnum):
    """
    Frame type generated (VR/360/3D/default).
    """

    FRAME_TYPE_DEFAULT = "FRAME_TYPE_DEFAULT"
    FRAME_TYPE_VR = "FRAME_TYPE_VR"
    FRAME_TYPE360 = "FRAME_TYPE_360"
    FRAME_TYPE3D = "FRAME_TYPE_3D"
    FRAME_TYPE_VR180LEFT_RIGHT = "FRAME_TYPE_VR180_LEFT_RIGHT"
    FRAME_TYPE_VR180TOP_BOTTOM = "FRAME_TYPE_VR180_TOP_BOTTOM"

    def visit(
        self,
        frame_type_default: typing.Callable[[], T_Result],
        frame_type_vr: typing.Callable[[], T_Result],
        frame_type360: typing.Callable[[], T_Result],
        frame_type3d: typing.Callable[[], T_Result],
        frame_type_vr180left_right: typing.Callable[[], T_Result],
        frame_type_vr180top_bottom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoPipelineViperThumbnailerColumnDataFrameTypeGenerated.FRAME_TYPE_DEFAULT:
            return frame_type_default()
        if self is VideoPipelineViperThumbnailerColumnDataFrameTypeGenerated.FRAME_TYPE_VR:
            return frame_type_vr()
        if self is VideoPipelineViperThumbnailerColumnDataFrameTypeGenerated.FRAME_TYPE360:
            return frame_type360()
        if self is VideoPipelineViperThumbnailerColumnDataFrameTypeGenerated.FRAME_TYPE3D:
            return frame_type3d()
        if self is VideoPipelineViperThumbnailerColumnDataFrameTypeGenerated.FRAME_TYPE_VR180LEFT_RIGHT:
            return frame_type_vr180left_right()
        if self is VideoPipelineViperThumbnailerColumnDataFrameTypeGenerated.FRAME_TYPE_VR180TOP_BOTTOM:
            return frame_type_vr180top_bottom()
