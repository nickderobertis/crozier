

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreLandmarkReferenceProtoTravelModeItem(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    TRAVEL_MOTOR_VEHICLE = "TRAVEL_MOTOR_VEHICLE"
    TRAVEL_AUTO = "TRAVEL_AUTO"
    TRAVEL_TWO_WHEELER = "TRAVEL_TWO_WHEELER"
    TRAVEL_BICYCLE = "TRAVEL_BICYCLE"
    TRAVEL_PEDESTRIAN = "TRAVEL_PEDESTRIAN"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        travel_motor_vehicle: typing.Callable[[], T_Result],
        travel_auto: typing.Callable[[], T_Result],
        travel_two_wheeler: typing.Callable[[], T_Result],
        travel_bicycle: typing.Callable[[], T_Result],
        travel_pedestrian: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreLandmarkReferenceProtoTravelModeItem.UNKNOWN:
            return unknown()
        if self is GeostoreLandmarkReferenceProtoTravelModeItem.TRAVEL_MOTOR_VEHICLE:
            return travel_motor_vehicle()
        if self is GeostoreLandmarkReferenceProtoTravelModeItem.TRAVEL_AUTO:
            return travel_auto()
        if self is GeostoreLandmarkReferenceProtoTravelModeItem.TRAVEL_TWO_WHEELER:
            return travel_two_wheeler()
        if self is GeostoreLandmarkReferenceProtoTravelModeItem.TRAVEL_BICYCLE:
            return travel_bicycle()
        if self is GeostoreLandmarkReferenceProtoTravelModeItem.TRAVEL_PEDESTRIAN:
            return travel_pedestrian()
