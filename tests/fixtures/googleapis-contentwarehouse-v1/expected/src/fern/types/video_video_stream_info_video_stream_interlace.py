

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoVideoStreamInfoVideoStreamInterlace(enum.StrEnum):
    """
    Information on interlaced video.
    """

    INTERLACE_NONE = "INTERLACE_NONE"
    INTERLACE_PIC_AFF = "INTERLACE_PIC_AFF"
    INTERLACE_MB_AFF = "INTERLACE_MB_AFF"

    def visit(
        self,
        interlace_none: typing.Callable[[], T_Result],
        interlace_pic_aff: typing.Callable[[], T_Result],
        interlace_mb_aff: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoVideoStreamInfoVideoStreamInterlace.INTERLACE_NONE:
            return interlace_none()
        if self is VideoVideoStreamInfoVideoStreamInterlace.INTERLACE_PIC_AFF:
            return interlace_pic_aff()
        if self is VideoVideoStreamInfoVideoStreamInterlace.INTERLACE_MB_AFF:
            return interlace_mb_aff()
