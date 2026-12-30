

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageExifImageEmbeddedMetadataImgDirectionRef(enum.StrEnum):
    DIRECTION_REF_TRUE = "DirectionRef_True"
    DIRECTION_REF_MAGNETIC = "DirectionRef_Magnetic"

    def visit(
        self, direction_ref_true: typing.Callable[[], T_Result], direction_ref_magnetic: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is ImageExifImageEmbeddedMetadataImgDirectionRef.DIRECTION_REF_TRUE:
            return direction_ref_true()
        if self is ImageExifImageEmbeddedMetadataImgDirectionRef.DIRECTION_REF_MAGNETIC:
            return direction_ref_magnetic()
