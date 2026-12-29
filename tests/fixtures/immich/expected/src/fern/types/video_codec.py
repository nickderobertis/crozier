

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoCodec(enum.StrEnum):
    """
    Target video codec
    """

    H264 = "h264"
    HEVC = "hevc"
    VP9 = "vp9"
    AV1 = "av1"

    def visit(
        self,
        h264: typing.Callable[[], T_Result],
        hevc: typing.Callable[[], T_Result],
        vp9: typing.Callable[[], T_Result],
        av1: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoCodec.H264:
            return h264()
        if self is VideoCodec.HEVC:
            return hevc()
        if self is VideoCodec.VP9:
            return vp9()
        if self is VideoCodec.AV1:
            return av1()
