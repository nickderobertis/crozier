

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DrishtiVesperMovingThumbnailMovingThumbnailerVersion(enum.StrEnum):
    """
    If set, this is the algorithm version used to generate this moving thumbnail.
    """

    V0 = "V0"
    V1 = "V1"
    DEPRECATED_V2 = "DEPRECATED_V2"
    DEPRECATED_V3 = "DEPRECATED_V3"
    V4 = "V4"
    V5 = "V5"
    V6 = "V6"
    SHORT_PREVIEW_V0 = "SHORT_PREVIEW_V0"
    LIVE_MOVING_THUMBNAILER = "LIVE_MOVING_THUMBNAILER"
    MANUAL = "MANUAL"

    def visit(
        self,
        v0: typing.Callable[[], T_Result],
        v1: typing.Callable[[], T_Result],
        deprecated_v2: typing.Callable[[], T_Result],
        deprecated_v3: typing.Callable[[], T_Result],
        v4: typing.Callable[[], T_Result],
        v5: typing.Callable[[], T_Result],
        v6: typing.Callable[[], T_Result],
        short_preview_v0: typing.Callable[[], T_Result],
        live_moving_thumbnailer: typing.Callable[[], T_Result],
        manual: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DrishtiVesperMovingThumbnailMovingThumbnailerVersion.V0:
            return v0()
        if self is DrishtiVesperMovingThumbnailMovingThumbnailerVersion.V1:
            return v1()
        if self is DrishtiVesperMovingThumbnailMovingThumbnailerVersion.DEPRECATED_V2:
            return deprecated_v2()
        if self is DrishtiVesperMovingThumbnailMovingThumbnailerVersion.DEPRECATED_V3:
            return deprecated_v3()
        if self is DrishtiVesperMovingThumbnailMovingThumbnailerVersion.V4:
            return v4()
        if self is DrishtiVesperMovingThumbnailMovingThumbnailerVersion.V5:
            return v5()
        if self is DrishtiVesperMovingThumbnailMovingThumbnailerVersion.V6:
            return v6()
        if self is DrishtiVesperMovingThumbnailMovingThumbnailerVersion.SHORT_PREVIEW_V0:
            return short_preview_v0()
        if self is DrishtiVesperMovingThumbnailMovingThumbnailerVersion.LIVE_MOVING_THUMBNAILER:
            return live_moving_thumbnailer()
        if self is DrishtiVesperMovingThumbnailMovingThumbnailerVersion.MANUAL:
            return manual()
