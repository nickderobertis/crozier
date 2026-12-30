

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoFileHdr(enum.StrEnum):
    SDR = "sdr"
    HDR10 = "hdr10"
    HLG = "hlg"
    DOLBY = "dolby"

    def visit(
        self,
        sdr: typing.Callable[[], T_Result],
        hdr10: typing.Callable[[], T_Result],
        hlg: typing.Callable[[], T_Result],
        dolby: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoFileHdr.SDR:
            return sdr()
        if self is VideoFileHdr.HDR10:
            return hdr10()
        if self is VideoFileHdr.HLG:
            return hlg()
        if self is VideoFileHdr.DOLBY:
            return dolby()
