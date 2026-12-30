

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoMediaOverviewProjection(enum.StrEnum):
    PROJECTION_UNKNOWN = "PROJECTION_UNKNOWN"
    PROJECTION_RECTANGULAR = "PROJECTION_RECTANGULAR"
    PROJECTION_SPHERICAL = "PROJECTION_SPHERICAL"
    PROJECTION_PARTIALLY_SPHERICAL = "PROJECTION_PARTIALLY_SPHERICAL"

    def visit(
        self,
        projection_unknown: typing.Callable[[], T_Result],
        projection_rectangular: typing.Callable[[], T_Result],
        projection_spherical: typing.Callable[[], T_Result],
        projection_partially_spherical: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoMediaOverviewProjection.PROJECTION_UNKNOWN:
            return projection_unknown()
        if self is VideoMediaOverviewProjection.PROJECTION_RECTANGULAR:
            return projection_rectangular()
        if self is VideoMediaOverviewProjection.PROJECTION_SPHERICAL:
            return projection_spherical()
        if self is VideoMediaOverviewProjection.PROJECTION_PARTIALLY_SPHERICAL:
            return projection_partially_spherical()
