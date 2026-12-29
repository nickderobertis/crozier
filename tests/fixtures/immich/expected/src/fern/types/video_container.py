

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoContainer(enum.StrEnum):
    """
    Accepted video containers
    """

    MOV = "mov"
    MP4 = "mp4"
    OGG = "ogg"
    WEBM = "webm"

    def visit(
        self,
        mov: typing.Callable[[], T_Result],
        mp4: typing.Callable[[], T_Result],
        ogg: typing.Callable[[], T_Result],
        webm: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoContainer.MOV:
            return mov()
        if self is VideoContainer.MP4:
            return mp4()
        if self is VideoContainer.OGG:
            return ogg()
        if self is VideoContainer.WEBM:
            return webm()
