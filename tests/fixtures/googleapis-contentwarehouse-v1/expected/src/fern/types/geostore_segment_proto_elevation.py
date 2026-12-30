

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreSegmentProtoElevation(enum.StrEnum):
    """
    clang-format on
    """

    ELEVATION_NORMAL = "ELEVATION_NORMAL"
    ELEVATION_BRIDGE = "ELEVATION_BRIDGE"
    ELEVATION_TUNNEL = "ELEVATION_TUNNEL"
    ELEVATION_SKYWAY = "ELEVATION_SKYWAY"
    ELEVATION_STAIRWAY = "ELEVATION_STAIRWAY"
    ELEVATION_ESCALATOR = "ELEVATION_ESCALATOR"
    ELEVATION_ELEVATOR = "ELEVATION_ELEVATOR"
    ELEVATION_SLOPEWAY = "ELEVATION_SLOPEWAY"
    ELEVATION_MOVING_WALKWAY = "ELEVATION_MOVING_WALKWAY"

    def visit(
        self,
        elevation_normal: typing.Callable[[], T_Result],
        elevation_bridge: typing.Callable[[], T_Result],
        elevation_tunnel: typing.Callable[[], T_Result],
        elevation_skyway: typing.Callable[[], T_Result],
        elevation_stairway: typing.Callable[[], T_Result],
        elevation_escalator: typing.Callable[[], T_Result],
        elevation_elevator: typing.Callable[[], T_Result],
        elevation_slopeway: typing.Callable[[], T_Result],
        elevation_moving_walkway: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreSegmentProtoElevation.ELEVATION_NORMAL:
            return elevation_normal()
        if self is GeostoreSegmentProtoElevation.ELEVATION_BRIDGE:
            return elevation_bridge()
        if self is GeostoreSegmentProtoElevation.ELEVATION_TUNNEL:
            return elevation_tunnel()
        if self is GeostoreSegmentProtoElevation.ELEVATION_SKYWAY:
            return elevation_skyway()
        if self is GeostoreSegmentProtoElevation.ELEVATION_STAIRWAY:
            return elevation_stairway()
        if self is GeostoreSegmentProtoElevation.ELEVATION_ESCALATOR:
            return elevation_escalator()
        if self is GeostoreSegmentProtoElevation.ELEVATION_ELEVATOR:
            return elevation_elevator()
        if self is GeostoreSegmentProtoElevation.ELEVATION_SLOPEWAY:
            return elevation_slopeway()
        if self is GeostoreSegmentProtoElevation.ELEVATION_MOVING_WALKWAY:
            return elevation_moving_walkway()
