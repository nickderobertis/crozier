

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DrishtiVesperThumbnailType(enum.StrEnum):
    """
    Thumbnail type.
    """

    UNKNOWN = "UNKNOWN"
    MAIN_THUMB_CUSTOM = "MAIN_THUMB_CUSTOM"
    MAIN_THUMB_NON_CUSTOM = "MAIN_THUMB_NON_CUSTOM"
    SHOT_THUMB = "SHOT_THUMB"
    NUMBERED_THUMB = "NUMBERED_THUMB"
    KEY_FRAME = "KEY_FRAME"
    FRAME = "FRAME"
    AUTO = "AUTO"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        main_thumb_custom: typing.Callable[[], T_Result],
        main_thumb_non_custom: typing.Callable[[], T_Result],
        shot_thumb: typing.Callable[[], T_Result],
        numbered_thumb: typing.Callable[[], T_Result],
        key_frame: typing.Callable[[], T_Result],
        frame: typing.Callable[[], T_Result],
        auto: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DrishtiVesperThumbnailType.UNKNOWN:
            return unknown()
        if self is DrishtiVesperThumbnailType.MAIN_THUMB_CUSTOM:
            return main_thumb_custom()
        if self is DrishtiVesperThumbnailType.MAIN_THUMB_NON_CUSTOM:
            return main_thumb_non_custom()
        if self is DrishtiVesperThumbnailType.SHOT_THUMB:
            return shot_thumb()
        if self is DrishtiVesperThumbnailType.NUMBERED_THUMB:
            return numbered_thumb()
        if self is DrishtiVesperThumbnailType.KEY_FRAME:
            return key_frame()
        if self is DrishtiVesperThumbnailType.FRAME:
            return frame()
        if self is DrishtiVesperThumbnailType.AUTO:
            return auto()
