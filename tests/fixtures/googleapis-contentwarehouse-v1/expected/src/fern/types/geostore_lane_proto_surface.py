

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreLaneProtoSurface(enum.StrEnum):
    """
    clang-format on LINT.ThenChange(//depot/google3/geostore/base/proto/segment.proto) Unlike the surface in SegmentProto, this field does not have a default value. This is because the lane-level surface overrides the segment-level surface. The lane's surface should be unset unless explicitly overriding the segment's surface.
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
        if self is GeostoreLaneProtoSurface.SURFACE_UNKNOWN:
            return surface_unknown()
        if self is GeostoreLaneProtoSurface.SURFACE_PAVED:
            return surface_paved()
        if self is GeostoreLaneProtoSurface.SURFACE_ASPHALT:
            return surface_asphalt()
        if self is GeostoreLaneProtoSurface.SURFACE_CONCRETE:
            return surface_concrete()
        if self is GeostoreLaneProtoSurface.SURFACE_CHIPSEAL:
            return surface_chipseal()
        if self is GeostoreLaneProtoSurface.SURFACE_BRICK:
            return surface_brick()
        if self is GeostoreLaneProtoSurface.SURFACE_SETT:
            return surface_sett()
        if self is GeostoreLaneProtoSurface.SURFACE_COBBLESTONE:
            return surface_cobblestone()
        if self is GeostoreLaneProtoSurface.SURFACE_UNPAVED:
            return surface_unpaved()
        if self is GeostoreLaneProtoSurface.SURFACE_GRAVEL:
            return surface_gravel()
        if self is GeostoreLaneProtoSurface.SURFACE_DIRT:
            return surface_dirt()
        if self is GeostoreLaneProtoSurface.SURFACE_SAND:
            return surface_sand()
