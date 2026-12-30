

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreRoadSignComponentProtoRouteDirection(enum.StrEnum):
    """
    The direction of traffic for the referenced TYPE_ROUTE feature.
    """

    DIRECTION_NONE = "DIRECTION_NONE"
    DIRECTION_NORTH = "DIRECTION_NORTH"
    DIRECTION_EAST = "DIRECTION_EAST"
    DIRECTION_SOUTH = "DIRECTION_SOUTH"
    DIRECTION_WEST = "DIRECTION_WEST"
    DIRECTION_NORTHEAST = "DIRECTION_NORTHEAST"
    DIRECTION_NORTHWEST = "DIRECTION_NORTHWEST"
    DIRECTION_SOUTHEAST = "DIRECTION_SOUTHEAST"
    DIRECTION_SOUTHWEST = "DIRECTION_SOUTHWEST"
    DIRECTION_INNER = "DIRECTION_INNER"
    DIRECTION_OUTER = "DIRECTION_OUTER"

    def visit(
        self,
        direction_none: typing.Callable[[], T_Result],
        direction_north: typing.Callable[[], T_Result],
        direction_east: typing.Callable[[], T_Result],
        direction_south: typing.Callable[[], T_Result],
        direction_west: typing.Callable[[], T_Result],
        direction_northeast: typing.Callable[[], T_Result],
        direction_northwest: typing.Callable[[], T_Result],
        direction_southeast: typing.Callable[[], T_Result],
        direction_southwest: typing.Callable[[], T_Result],
        direction_inner: typing.Callable[[], T_Result],
        direction_outer: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreRoadSignComponentProtoRouteDirection.DIRECTION_NONE:
            return direction_none()
        if self is GeostoreRoadSignComponentProtoRouteDirection.DIRECTION_NORTH:
            return direction_north()
        if self is GeostoreRoadSignComponentProtoRouteDirection.DIRECTION_EAST:
            return direction_east()
        if self is GeostoreRoadSignComponentProtoRouteDirection.DIRECTION_SOUTH:
            return direction_south()
        if self is GeostoreRoadSignComponentProtoRouteDirection.DIRECTION_WEST:
            return direction_west()
        if self is GeostoreRoadSignComponentProtoRouteDirection.DIRECTION_NORTHEAST:
            return direction_northeast()
        if self is GeostoreRoadSignComponentProtoRouteDirection.DIRECTION_NORTHWEST:
            return direction_northwest()
        if self is GeostoreRoadSignComponentProtoRouteDirection.DIRECTION_SOUTHEAST:
            return direction_southeast()
        if self is GeostoreRoadSignComponentProtoRouteDirection.DIRECTION_SOUTHWEST:
            return direction_southwest()
        if self is GeostoreRoadSignComponentProtoRouteDirection.DIRECTION_INNER:
            return direction_inner()
        if self is GeostoreRoadSignComponentProtoRouteDirection.DIRECTION_OUTER:
            return direction_outer()
