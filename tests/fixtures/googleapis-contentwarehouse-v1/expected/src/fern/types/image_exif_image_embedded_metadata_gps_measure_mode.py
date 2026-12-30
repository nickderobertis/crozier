

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageExifImageEmbeddedMetadataGpsMeasureMode(enum.StrEnum):
    MEASURE_MODE2D = "MEASURE_MODE_2D"
    MEASURE_MODE3D = "MEASURE_MODE_3D"

    def visit(
        self, measure_mode2d: typing.Callable[[], T_Result], measure_mode3d: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is ImageExifImageEmbeddedMetadataGpsMeasureMode.MEASURE_MODE2D:
            return measure_mode2d()
        if self is ImageExifImageEmbeddedMetadataGpsMeasureMode.MEASURE_MODE3D:
            return measure_mode3d()
