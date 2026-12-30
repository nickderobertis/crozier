

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DrishtiVesperThumbnailThumbnailerModelVersion(enum.StrEnum):
    """
    Thumbnailer Version.
    """

    VERSION_UNKNOWN = "VERSION_UNKNOWN"
    VERSION_FIRST = "VERSION_FIRST"
    VERSION_RANDOM = "VERSION_RANDOM"
    VERSION4 = "VERSION_4"
    VERSION5 = "VERSION_5"
    VERSION6 = "VERSION_6"
    VERSION7 = "VERSION_7"
    VERSION8 = "VERSION_8"
    VERSION_SHORTS4 = "VERSION_SHORTS_4"
    VERSION_SHORTS5 = "VERSION_SHORTS_5"
    VERSION_SHORTS6 = "VERSION_SHORTS_6"
    VERSION_STORY4 = "VERSION_STORY_4"
    VERSION_STORY5 = "VERSION_STORY_5"
    VERSION_MOVING4 = "VERSION_MOVING_4"
    VERSION_MOVING5 = "VERSION_MOVING_5"
    VERSION_MOVING6 = "VERSION_MOVING_6"
    VERSION_MOVING_SHORTS0 = "VERSION_MOVING_SHORTS_0"
    VERSION_MOVING_LIVE0 = "VERSION_MOVING_LIVE_0"
    VERSION_MOVING_MANUAL0 = "VERSION_MOVING_MANUAL_0"
    VERSION_LITE1 = "VERSION_LITE_1"
    VERSION_CUSTOM = "VERSION_CUSTOM"
    VERSION_REJECTED = "VERSION_REJECTED"

    def visit(
        self,
        version_unknown: typing.Callable[[], T_Result],
        version_first: typing.Callable[[], T_Result],
        version_random: typing.Callable[[], T_Result],
        version4: typing.Callable[[], T_Result],
        version5: typing.Callable[[], T_Result],
        version6: typing.Callable[[], T_Result],
        version7: typing.Callable[[], T_Result],
        version8: typing.Callable[[], T_Result],
        version_shorts4: typing.Callable[[], T_Result],
        version_shorts5: typing.Callable[[], T_Result],
        version_shorts6: typing.Callable[[], T_Result],
        version_story4: typing.Callable[[], T_Result],
        version_story5: typing.Callable[[], T_Result],
        version_moving4: typing.Callable[[], T_Result],
        version_moving5: typing.Callable[[], T_Result],
        version_moving6: typing.Callable[[], T_Result],
        version_moving_shorts0: typing.Callable[[], T_Result],
        version_moving_live0: typing.Callable[[], T_Result],
        version_moving_manual0: typing.Callable[[], T_Result],
        version_lite1: typing.Callable[[], T_Result],
        version_custom: typing.Callable[[], T_Result],
        version_rejected: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DrishtiVesperThumbnailThumbnailerModelVersion.VERSION_UNKNOWN:
            return version_unknown()
        if self is DrishtiVesperThumbnailThumbnailerModelVersion.VERSION_FIRST:
            return version_first()
        if self is DrishtiVesperThumbnailThumbnailerModelVersion.VERSION_RANDOM:
            return version_random()
        if self is DrishtiVesperThumbnailThumbnailerModelVersion.VERSION4:
            return version4()
        if self is DrishtiVesperThumbnailThumbnailerModelVersion.VERSION5:
            return version5()
        if self is DrishtiVesperThumbnailThumbnailerModelVersion.VERSION6:
            return version6()
        if self is DrishtiVesperThumbnailThumbnailerModelVersion.VERSION7:
            return version7()
        if self is DrishtiVesperThumbnailThumbnailerModelVersion.VERSION8:
            return version8()
        if self is DrishtiVesperThumbnailThumbnailerModelVersion.VERSION_SHORTS4:
            return version_shorts4()
        if self is DrishtiVesperThumbnailThumbnailerModelVersion.VERSION_SHORTS5:
            return version_shorts5()
        if self is DrishtiVesperThumbnailThumbnailerModelVersion.VERSION_SHORTS6:
            return version_shorts6()
        if self is DrishtiVesperThumbnailThumbnailerModelVersion.VERSION_STORY4:
            return version_story4()
        if self is DrishtiVesperThumbnailThumbnailerModelVersion.VERSION_STORY5:
            return version_story5()
        if self is DrishtiVesperThumbnailThumbnailerModelVersion.VERSION_MOVING4:
            return version_moving4()
        if self is DrishtiVesperThumbnailThumbnailerModelVersion.VERSION_MOVING5:
            return version_moving5()
        if self is DrishtiVesperThumbnailThumbnailerModelVersion.VERSION_MOVING6:
            return version_moving6()
        if self is DrishtiVesperThumbnailThumbnailerModelVersion.VERSION_MOVING_SHORTS0:
            return version_moving_shorts0()
        if self is DrishtiVesperThumbnailThumbnailerModelVersion.VERSION_MOVING_LIVE0:
            return version_moving_live0()
        if self is DrishtiVesperThumbnailThumbnailerModelVersion.VERSION_MOVING_MANUAL0:
            return version_moving_manual0()
        if self is DrishtiVesperThumbnailThumbnailerModelVersion.VERSION_LITE1:
            return version_lite1()
        if self is DrishtiVesperThumbnailThumbnailerModelVersion.VERSION_CUSTOM:
            return version_custom()
        if self is DrishtiVesperThumbnailThumbnailerModelVersion.VERSION_REJECTED:
            return version_rejected()
