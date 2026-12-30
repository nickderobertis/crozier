

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreSegmentProtoBicycleFacility(enum.StrEnum):
    """
    clang-format on
    """

    BICYCLE_FACILITY_SEPARATE_TRAIL = "BICYCLE_FACILITY_SEPARATE_TRAIL"
    BICYCLE_FACILITY_PEDESTRIAN_PATH = "BICYCLE_FACILITY_PEDESTRIAN_PATH"
    BICYCLE_FACILITY_BIKE_FRIENDLY_PEDESTRIAN_PATH = "BICYCLE_FACILITY_BIKE_FRIENDLY_PEDESTRIAN_PATH"
    BICYCLE_FACILITY_SHARED_ROAD = "BICYCLE_FACILITY_SHARED_ROAD"
    BICYCLE_FACILITY_BIKE_LANE = "BICYCLE_FACILITY_BIKE_LANE"
    BICYCLE_FACILITY_BIKE_LANE_WITH_PEDESTRIAN_PATH = "BICYCLE_FACILITY_BIKE_LANE_WITH_PEDESTRIAN_PATH"
    BICYCLE_FACILITY_WIDE_SHOULDER = "BICYCLE_FACILITY_WIDE_SHOULDER"
    BICYCLE_FACILITY_SHARROW = "BICYCLE_FACILITY_SHARROW"
    BICYCLE_FACILITY_SHARED_ROAD_WITH_PEDESTRIAN_PATH = "BICYCLE_FACILITY_SHARED_ROAD_WITH_PEDESTRIAN_PATH"

    def visit(
        self,
        bicycle_facility_separate_trail: typing.Callable[[], T_Result],
        bicycle_facility_pedestrian_path: typing.Callable[[], T_Result],
        bicycle_facility_bike_friendly_pedestrian_path: typing.Callable[[], T_Result],
        bicycle_facility_shared_road: typing.Callable[[], T_Result],
        bicycle_facility_bike_lane: typing.Callable[[], T_Result],
        bicycle_facility_bike_lane_with_pedestrian_path: typing.Callable[[], T_Result],
        bicycle_facility_wide_shoulder: typing.Callable[[], T_Result],
        bicycle_facility_sharrow: typing.Callable[[], T_Result],
        bicycle_facility_shared_road_with_pedestrian_path: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreSegmentProtoBicycleFacility.BICYCLE_FACILITY_SEPARATE_TRAIL:
            return bicycle_facility_separate_trail()
        if self is GeostoreSegmentProtoBicycleFacility.BICYCLE_FACILITY_PEDESTRIAN_PATH:
            return bicycle_facility_pedestrian_path()
        if self is GeostoreSegmentProtoBicycleFacility.BICYCLE_FACILITY_BIKE_FRIENDLY_PEDESTRIAN_PATH:
            return bicycle_facility_bike_friendly_pedestrian_path()
        if self is GeostoreSegmentProtoBicycleFacility.BICYCLE_FACILITY_SHARED_ROAD:
            return bicycle_facility_shared_road()
        if self is GeostoreSegmentProtoBicycleFacility.BICYCLE_FACILITY_BIKE_LANE:
            return bicycle_facility_bike_lane()
        if self is GeostoreSegmentProtoBicycleFacility.BICYCLE_FACILITY_BIKE_LANE_WITH_PEDESTRIAN_PATH:
            return bicycle_facility_bike_lane_with_pedestrian_path()
        if self is GeostoreSegmentProtoBicycleFacility.BICYCLE_FACILITY_WIDE_SHOULDER:
            return bicycle_facility_wide_shoulder()
        if self is GeostoreSegmentProtoBicycleFacility.BICYCLE_FACILITY_SHARROW:
            return bicycle_facility_sharrow()
        if self is GeostoreSegmentProtoBicycleFacility.BICYCLE_FACILITY_SHARED_ROAD_WITH_PEDESTRIAN_PATH:
            return bicycle_facility_shared_road_with_pedestrian_path()
