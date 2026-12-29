

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DrishtiVesperMovingThumbnailName(enum.StrEnum):
    """
    MovingThumbnail name.
    """

    UNKNOWN = "UNKNOWN"
    MQDEFAULT = "MQDEFAULT"
    MQDEFAULT6S = "MQDEFAULT_6S"
    LQDEFAULT6S = "LQDEFAULT_6S"
    MQ220P5S = "MQ220P_5S"
    MQDEFAULT6S_HIGHLIGHT = "MQDEFAULT_6S_HIGHLIGHT"
    MQDEFAULT6S_PRE_HIGHLIGHT = "MQDEFAULT_6S_PRE_HIGHLIGHT"
    MQDEFAULT6S_THIRD_HIGHLIGHT = "MQDEFAULT_6S_THIRD_HIGHLIGHT"
    MQDEFAULT6S_ZOOM_IN = "MQDEFAULT_6S_ZOOM_IN"
    SD360P6S_ZOOM_IN = "SD360P_6S_ZOOM_IN"
    MQDEFAULT3S = "MQDEFAULT_3S"
    MQDEFAULT6S480X270 = "MQDEFAULT_6S_480x270"
    MQDEFAULT1S = "MQDEFAULT_1S"
    MQ_SHORTS_PREVIEW = "MQ_SHORTS_PREVIEW"
    HQ_SHORTS_PREVIEW = "HQ_SHORTS_PREVIEW"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        mqdefault: typing.Callable[[], T_Result],
        mqdefault6s: typing.Callable[[], T_Result],
        lqdefault6s: typing.Callable[[], T_Result],
        mq220p5s: typing.Callable[[], T_Result],
        mqdefault6s_highlight: typing.Callable[[], T_Result],
        mqdefault6s_pre_highlight: typing.Callable[[], T_Result],
        mqdefault6s_third_highlight: typing.Callable[[], T_Result],
        mqdefault6s_zoom_in: typing.Callable[[], T_Result],
        sd360p6s_zoom_in: typing.Callable[[], T_Result],
        mqdefault3s: typing.Callable[[], T_Result],
        mqdefault6s480x270: typing.Callable[[], T_Result],
        mqdefault1s: typing.Callable[[], T_Result],
        mq_shorts_preview: typing.Callable[[], T_Result],
        hq_shorts_preview: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DrishtiVesperMovingThumbnailName.UNKNOWN:
            return unknown()
        if self is DrishtiVesperMovingThumbnailName.MQDEFAULT:
            return mqdefault()
        if self is DrishtiVesperMovingThumbnailName.MQDEFAULT6S:
            return mqdefault6s()
        if self is DrishtiVesperMovingThumbnailName.LQDEFAULT6S:
            return lqdefault6s()
        if self is DrishtiVesperMovingThumbnailName.MQ220P5S:
            return mq220p5s()
        if self is DrishtiVesperMovingThumbnailName.MQDEFAULT6S_HIGHLIGHT:
            return mqdefault6s_highlight()
        if self is DrishtiVesperMovingThumbnailName.MQDEFAULT6S_PRE_HIGHLIGHT:
            return mqdefault6s_pre_highlight()
        if self is DrishtiVesperMovingThumbnailName.MQDEFAULT6S_THIRD_HIGHLIGHT:
            return mqdefault6s_third_highlight()
        if self is DrishtiVesperMovingThumbnailName.MQDEFAULT6S_ZOOM_IN:
            return mqdefault6s_zoom_in()
        if self is DrishtiVesperMovingThumbnailName.SD360P6S_ZOOM_IN:
            return sd360p6s_zoom_in()
        if self is DrishtiVesperMovingThumbnailName.MQDEFAULT3S:
            return mqdefault3s()
        if self is DrishtiVesperMovingThumbnailName.MQDEFAULT6S480X270:
            return mqdefault6s480x270()
        if self is DrishtiVesperMovingThumbnailName.MQDEFAULT1S:
            return mqdefault1s()
        if self is DrishtiVesperMovingThumbnailName.MQ_SHORTS_PREVIEW:
            return mq_shorts_preview()
        if self is DrishtiVesperMovingThumbnailName.HQ_SHORTS_PREVIEW:
            return hq_shorts_preview()
