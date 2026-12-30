

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageExifImageEmbeddedMetadataOrientation(enum.StrEnum):
    ORIENTATION0DEG = "ORIENTATION_0_DEG"
    ORIENTATION_MIRROR0DEG = "ORIENTATION_MIRROR_0_DEG"
    ORIENTATION180DEG = "ORIENTATION_180_DEG"
    ORIENTATION_MIRROR180DEG = "ORIENTATION_MIRROR_180_DEG"
    ORIENTATION_MIRROR270DEG = "ORIENTATION_MIRROR_270_DEG"
    ORIENTATION90DEG = "ORIENTATION_90_DEG"
    ORIENTATION_MIRROR90DEG = "ORIENTATION_MIRROR_90_DEG"
    ORIENTATION270DEG = "ORIENTATION_270_DEG"

    def visit(
        self,
        orientation0deg: typing.Callable[[], T_Result],
        orientation_mirror0deg: typing.Callable[[], T_Result],
        orientation180deg: typing.Callable[[], T_Result],
        orientation_mirror180deg: typing.Callable[[], T_Result],
        orientation_mirror270deg: typing.Callable[[], T_Result],
        orientation90deg: typing.Callable[[], T_Result],
        orientation_mirror90deg: typing.Callable[[], T_Result],
        orientation270deg: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageExifImageEmbeddedMetadataOrientation.ORIENTATION0DEG:
            return orientation0deg()
        if self is ImageExifImageEmbeddedMetadataOrientation.ORIENTATION_MIRROR0DEG:
            return orientation_mirror0deg()
        if self is ImageExifImageEmbeddedMetadataOrientation.ORIENTATION180DEG:
            return orientation180deg()
        if self is ImageExifImageEmbeddedMetadataOrientation.ORIENTATION_MIRROR180DEG:
            return orientation_mirror180deg()
        if self is ImageExifImageEmbeddedMetadataOrientation.ORIENTATION_MIRROR270DEG:
            return orientation_mirror270deg()
        if self is ImageExifImageEmbeddedMetadataOrientation.ORIENTATION90DEG:
            return orientation90deg()
        if self is ImageExifImageEmbeddedMetadataOrientation.ORIENTATION_MIRROR90DEG:
            return orientation_mirror90deg()
        if self is ImageExifImageEmbeddedMetadataOrientation.ORIENTATION270DEG:
            return orientation270deg()
