

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreSegmentProtoSurface(enum.StrEnum):
    """
    clang-format on LINT.ThenChange(//depot/google3/geostore/base/proto/lane.proto) Specific lanes may override this segment-level surface type.
    """

    SURFACE_UNKNOWN = "SURFACE_UNKNOWN"
    SURFACE_PAVED = "SURFACE_PAVED"
    SURFACE_ASPHALT = "SURFACE_ASPHALT"
    SURFACE_CONCRETE = "SURFACE_CONCRETE"
    SURFACE_CHIPSEAL = "SURFACE_CHIPSEAL"
    SURFACE_BRICK = "SURFACE_BRICK"
    SURFACE_SETT = "SURFACE_SETT"
    SURFACE_COBBLESTONE = "SURFACE_COBBLESTONE"
    SURFACE_UNPAVED = "SURFACE_UNPAVED"
    SURFACE_GRAVEL = "SURFACE_GRAVEL"
    SURFACE_DIRT = "SURFACE_DIRT"
    SURFACE_SAND = "SURFACE_SAND"

    def visit(
        self,
        surface_unknown: typing.Callable[[], T_Result],
        surface_paved: typing.Callable[[], T_Result],
        surface_asphalt: typing.Callable[[], T_Result],
        surface_concrete: typing.Callable[[], T_Result],
        surface_chipseal: typing.Callable[[], T_Result],
        surface_brick: typing.Callable[[], T_Result],
        surface_sett: typing.Callable[[], T_Result],
        surface_cobblestone: typing.Callable[[], T_Result],
        surface_unpaved: typing.Callable[[], T_Result],
        surface_gravel: typing.Callable[[], T_Result],
        surface_dirt: typing.Callable[[], T_Result],
        surface_sand: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreSegmentProtoSurface.SURFACE_UNKNOWN:
            return surface_unknown()
        if self is GeostoreSegmentProtoSurface.SURFACE_PAVED:
            return surface_paved()
        if self is GeostoreSegmentProtoSurface.SURFACE_ASPHALT:
            return surface_asphalt()
        if self is GeostoreSegmentProtoSurface.SURFACE_CONCRETE:
            return surface_concrete()
        if self is GeostoreSegmentProtoSurface.SURFACE_CHIPSEAL:
            return surface_chipseal()
        if self is GeostoreSegmentProtoSurface.SURFACE_BRICK:
            return surface_brick()
        if self is GeostoreSegmentProtoSurface.SURFACE_SETT:
            return surface_sett()
        if self is GeostoreSegmentProtoSurface.SURFACE_COBBLESTONE:
            return surface_cobblestone()
        if self is GeostoreSegmentProtoSurface.SURFACE_UNPAVED:
            return surface_unpaved()
        if self is GeostoreSegmentProtoSurface.SURFACE_GRAVEL:
            return surface_gravel()
        if self is GeostoreSegmentProtoSurface.SURFACE_DIRT:
            return surface_dirt()
        if self is GeostoreSegmentProtoSurface.SURFACE_SAND:
            return surface_sand()
