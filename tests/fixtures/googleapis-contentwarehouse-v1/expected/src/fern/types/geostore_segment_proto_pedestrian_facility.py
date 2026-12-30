

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreSegmentProtoPedestrianFacility(enum.StrEnum):
    """
    clang-format on
    """

    PEDESTRIAN_FACILITY_UNKNOWN = "PEDESTRIAN_FACILITY_UNKNOWN"
    PEDESTRIAN_FACILITY_NONE = "PEDESTRIAN_FACILITY_NONE"
    PEDESTRIAN_FACILITY_PRESENT = "PEDESTRIAN_FACILITY_PRESENT"
    PEDESTRIAN_FACILITY_SIDEWALK = "PEDESTRIAN_FACILITY_SIDEWALK"
    PEDESTRIAN_FACILITY_WIDE_SHOULDER = "PEDESTRIAN_FACILITY_WIDE_SHOULDER"

    def visit(
        self,
        pedestrian_facility_unknown: typing.Callable[[], T_Result],
        pedestrian_facility_none: typing.Callable[[], T_Result],
        pedestrian_facility_present: typing.Callable[[], T_Result],
        pedestrian_facility_sidewalk: typing.Callable[[], T_Result],
        pedestrian_facility_wide_shoulder: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreSegmentProtoPedestrianFacility.PEDESTRIAN_FACILITY_UNKNOWN:
            return pedestrian_facility_unknown()
        if self is GeostoreSegmentProtoPedestrianFacility.PEDESTRIAN_FACILITY_NONE:
            return pedestrian_facility_none()
        if self is GeostoreSegmentProtoPedestrianFacility.PEDESTRIAN_FACILITY_PRESENT:
            return pedestrian_facility_present()
        if self is GeostoreSegmentProtoPedestrianFacility.PEDESTRIAN_FACILITY_SIDEWALK:
            return pedestrian_facility_sidewalk()
        if self is GeostoreSegmentProtoPedestrianFacility.PEDESTRIAN_FACILITY_WIDE_SHOULDER:
            return pedestrian_facility_wide_shoulder()
