

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreSegmentProtoUsage(enum.StrEnum):
    """
    clang-format on LINT.ThenChange(//depot/google3/maps/pathfinder/pgraph/pgraph-segment-categories.cc)
    """

    USAGE_ANY = "USAGE_ANY"
    USAGE_RAMP = "USAGE_RAMP"
    USAGE_ON_RAMP = "USAGE_ON_RAMP"
    USAGE_OFF_RAMP = "USAGE_OFF_RAMP"
    USAGE_ON_OFF_RAMP = "USAGE_ON_OFF_RAMP"
    USAGE_INTERCHANGE = "USAGE_INTERCHANGE"
    USAGE_SPECIAL_TRAFFIC_FIGURE = "USAGE_SPECIAL_TRAFFIC_FIGURE"
    USAGE_ROUNDABOUT = "USAGE_ROUNDABOUT"
    USAGE_ROUNDABOUT_BYPASS = "USAGE_ROUNDABOUT_BYPASS"
    USAGE_ROUNDABOUT_INTERNAL_BYPASS = "USAGE_ROUNDABOUT_INTERNAL_BYPASS"
    USAGE_ROUNDABOUT_EXTERNAL_BYPASS = "USAGE_ROUNDABOUT_EXTERNAL_BYPASS"
    USAGE_ENCLOSED_TRAFFIC_AREA = "USAGE_ENCLOSED_TRAFFIC_AREA"
    USAGE_PEDESTRIAN_MALL = "USAGE_PEDESTRIAN_MALL"
    USAGE_MAJOR_PEDESTRIAN_MALL = "USAGE_MAJOR_PEDESTRIAN_MALL"
    USAGE_MINOR_PEDESTRIAN_MALL = "USAGE_MINOR_PEDESTRIAN_MALL"
    USAGE_WALKWAY = "USAGE_WALKWAY"
    USAGE_TRAIL = "USAGE_TRAIL"
    USAGE_STATION_PATH = "USAGE_STATION_PATH"
    USAGE_ACCESS_PATH = "USAGE_ACCESS_PATH"
    USAGE_CROSSING = "USAGE_CROSSING"
    USAGE_MARKED_CROSSING = "USAGE_MARKED_CROSSING"
    USAGE_UNMARKED_CROSSING = "USAGE_UNMARKED_CROSSING"
    USAGE_OVERPASS = "USAGE_OVERPASS"
    USAGE_UNDERPASS = "USAGE_UNDERPASS"
    USAGE_HALLWAY = "USAGE_HALLWAY"
    USAGE_TURN_SEGMENT = "USAGE_TURN_SEGMENT"
    USAGE_INDOOR_CONNECTION_PATH = "USAGE_INDOOR_CONNECTION_PATH"

    def visit(
        self,
        usage_any: typing.Callable[[], T_Result],
        usage_ramp: typing.Callable[[], T_Result],
        usage_on_ramp: typing.Callable[[], T_Result],
        usage_off_ramp: typing.Callable[[], T_Result],
        usage_on_off_ramp: typing.Callable[[], T_Result],
        usage_interchange: typing.Callable[[], T_Result],
        usage_special_traffic_figure: typing.Callable[[], T_Result],
        usage_roundabout: typing.Callable[[], T_Result],
        usage_roundabout_bypass: typing.Callable[[], T_Result],
        usage_roundabout_internal_bypass: typing.Callable[[], T_Result],
        usage_roundabout_external_bypass: typing.Callable[[], T_Result],
        usage_enclosed_traffic_area: typing.Callable[[], T_Result],
        usage_pedestrian_mall: typing.Callable[[], T_Result],
        usage_major_pedestrian_mall: typing.Callable[[], T_Result],
        usage_minor_pedestrian_mall: typing.Callable[[], T_Result],
        usage_walkway: typing.Callable[[], T_Result],
        usage_trail: typing.Callable[[], T_Result],
        usage_station_path: typing.Callable[[], T_Result],
        usage_access_path: typing.Callable[[], T_Result],
        usage_crossing: typing.Callable[[], T_Result],
        usage_marked_crossing: typing.Callable[[], T_Result],
        usage_unmarked_crossing: typing.Callable[[], T_Result],
        usage_overpass: typing.Callable[[], T_Result],
        usage_underpass: typing.Callable[[], T_Result],
        usage_hallway: typing.Callable[[], T_Result],
        usage_turn_segment: typing.Callable[[], T_Result],
        usage_indoor_connection_path: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreSegmentProtoUsage.USAGE_ANY:
            return usage_any()
        if self is GeostoreSegmentProtoUsage.USAGE_RAMP:
            return usage_ramp()
        if self is GeostoreSegmentProtoUsage.USAGE_ON_RAMP:
            return usage_on_ramp()
        if self is GeostoreSegmentProtoUsage.USAGE_OFF_RAMP:
            return usage_off_ramp()
        if self is GeostoreSegmentProtoUsage.USAGE_ON_OFF_RAMP:
            return usage_on_off_ramp()
        if self is GeostoreSegmentProtoUsage.USAGE_INTERCHANGE:
            return usage_interchange()
        if self is GeostoreSegmentProtoUsage.USAGE_SPECIAL_TRAFFIC_FIGURE:
            return usage_special_traffic_figure()
        if self is GeostoreSegmentProtoUsage.USAGE_ROUNDABOUT:
            return usage_roundabout()
        if self is GeostoreSegmentProtoUsage.USAGE_ROUNDABOUT_BYPASS:
            return usage_roundabout_bypass()
        if self is GeostoreSegmentProtoUsage.USAGE_ROUNDABOUT_INTERNAL_BYPASS:
            return usage_roundabout_internal_bypass()
        if self is GeostoreSegmentProtoUsage.USAGE_ROUNDABOUT_EXTERNAL_BYPASS:
            return usage_roundabout_external_bypass()
        if self is GeostoreSegmentProtoUsage.USAGE_ENCLOSED_TRAFFIC_AREA:
            return usage_enclosed_traffic_area()
        if self is GeostoreSegmentProtoUsage.USAGE_PEDESTRIAN_MALL:
            return usage_pedestrian_mall()
        if self is GeostoreSegmentProtoUsage.USAGE_MAJOR_PEDESTRIAN_MALL:
            return usage_major_pedestrian_mall()
        if self is GeostoreSegmentProtoUsage.USAGE_MINOR_PEDESTRIAN_MALL:
            return usage_minor_pedestrian_mall()
        if self is GeostoreSegmentProtoUsage.USAGE_WALKWAY:
            return usage_walkway()
        if self is GeostoreSegmentProtoUsage.USAGE_TRAIL:
            return usage_trail()
        if self is GeostoreSegmentProtoUsage.USAGE_STATION_PATH:
            return usage_station_path()
        if self is GeostoreSegmentProtoUsage.USAGE_ACCESS_PATH:
            return usage_access_path()
        if self is GeostoreSegmentProtoUsage.USAGE_CROSSING:
            return usage_crossing()
        if self is GeostoreSegmentProtoUsage.USAGE_MARKED_CROSSING:
            return usage_marked_crossing()
        if self is GeostoreSegmentProtoUsage.USAGE_UNMARKED_CROSSING:
            return usage_unmarked_crossing()
        if self is GeostoreSegmentProtoUsage.USAGE_OVERPASS:
            return usage_overpass()
        if self is GeostoreSegmentProtoUsage.USAGE_UNDERPASS:
            return usage_underpass()
        if self is GeostoreSegmentProtoUsage.USAGE_HALLWAY:
            return usage_hallway()
        if self is GeostoreSegmentProtoUsage.USAGE_TURN_SEGMENT:
            return usage_turn_segment()
        if self is GeostoreSegmentProtoUsage.USAGE_INDOOR_CONNECTION_PATH:
            return usage_indoor_connection_path()
