

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DrishtiVesperMovingThumbnailType(enum.StrEnum):
    """
    MovingThumbnail type.
    """

    TYPE_UNKNOWN = "TYPE_UNKNOWN"
    AN_GIF = "AN_GIF"
    AN_WEBP = "AN_WEBP"
    AN_MP4 = "AN_MP4"
    AN_WEBM = "AN_WEBM"

    def visit(
        self,
        type_unknown: typing.Callable[[], T_Result],
        an_gif: typing.Callable[[], T_Result],
        an_webp: typing.Callable[[], T_Result],
        an_mp4: typing.Callable[[], T_Result],
        an_webm: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DrishtiVesperMovingThumbnailType.TYPE_UNKNOWN:
            return type_unknown()
        if self is DrishtiVesperMovingThumbnailType.AN_GIF:
            return an_gif()
        if self is DrishtiVesperMovingThumbnailType.AN_WEBP:
            return an_webp()
        if self is DrishtiVesperMovingThumbnailType.AN_MP4:
            return an_mp4()
        if self is DrishtiVesperMovingThumbnailType.AN_WEBM:
            return an_webm()
