

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageExifImageEmbeddedMetadataFocusMode(enum.StrEnum):
    MANUAL_FOCUS = "MANUAL_FOCUS"
    AF_ONE_SHOT = "AF_ONE_SHOT"
    AF_CONTINUOUS = "AF_CONTINUOUS"
    AF_AUTO = "AF_AUTO"
    OTHER_FOCUS = "OTHER_FOCUS"

    def visit(
        self,
        manual_focus: typing.Callable[[], T_Result],
        af_one_shot: typing.Callable[[], T_Result],
        af_continuous: typing.Callable[[], T_Result],
        af_auto: typing.Callable[[], T_Result],
        other_focus: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageExifImageEmbeddedMetadataFocusMode.MANUAL_FOCUS:
            return manual_focus()
        if self is ImageExifImageEmbeddedMetadataFocusMode.AF_ONE_SHOT:
            return af_one_shot()
        if self is ImageExifImageEmbeddedMetadataFocusMode.AF_CONTINUOUS:
            return af_continuous()
        if self is ImageExifImageEmbeddedMetadataFocusMode.AF_AUTO:
            return af_auto()
        if self is ImageExifImageEmbeddedMetadataFocusMode.OTHER_FOCUS:
            return other_focus()
