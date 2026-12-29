

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PointingKind(enum.StrEnum):
    FIVE_POINT_PARAMETERS = "FivePointParameters"
    SINGLE_POINT_PARAMETERS = "SinglePointParameters"
    CROSS_SCAN_PARAMETERS = "CrossScanParameters"
    RASTER_PARAMETERS = "RasterParameters"
    STAR_RASTER_PARAMETERS = "StarRasterParameters"
    SPIRAL_PARAMETERS = "SpiralParameters"
    POINTED_MOSAIC_PARAMETERS = "PointedMosaicParameters"

    def visit(
        self,
        five_point_parameters: typing.Callable[[], T_Result],
        single_point_parameters: typing.Callable[[], T_Result],
        cross_scan_parameters: typing.Callable[[], T_Result],
        raster_parameters: typing.Callable[[], T_Result],
        star_raster_parameters: typing.Callable[[], T_Result],
        spiral_parameters: typing.Callable[[], T_Result],
        pointed_mosaic_parameters: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PointingKind.FIVE_POINT_PARAMETERS:
            return five_point_parameters()
        if self is PointingKind.SINGLE_POINT_PARAMETERS:
            return single_point_parameters()
        if self is PointingKind.CROSS_SCAN_PARAMETERS:
            return cross_scan_parameters()
        if self is PointingKind.RASTER_PARAMETERS:
            return raster_parameters()
        if self is PointingKind.STAR_RASTER_PARAMETERS:
            return star_raster_parameters()
        if self is PointingKind.SPIRAL_PARAMETERS:
            return spiral_parameters()
        if self is PointingKind.POINTED_MOSAIC_PARAMETERS:
            return pointed_mosaic_parameters()
