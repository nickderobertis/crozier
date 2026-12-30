

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreAccessPointProtoUnsuitableTravelModeItem(enum.StrEnum):
    TRAVEL_MODE_MOTOR_VEHICLE = "TRAVEL_MODE_MOTOR_VEHICLE"
    TRAVEL_MODE_AUTO = "TRAVEL_MODE_AUTO"
    TRAVEL_MODE_TWO_WHEELER = "TRAVEL_MODE_TWO_WHEELER"
    TRAVEL_MODE_BICYCLE = "TRAVEL_MODE_BICYCLE"
    TRAVEL_MODE_PEDESTRIAN = "TRAVEL_MODE_PEDESTRIAN"
    TRAVEL_MODE_PUBLIC_TRANSIT = "TRAVEL_MODE_PUBLIC_TRANSIT"

    def visit(
        self,
        travel_mode_motor_vehicle: typing.Callable[[], T_Result],
        travel_mode_auto: typing.Callable[[], T_Result],
        travel_mode_two_wheeler: typing.Callable[[], T_Result],
        travel_mode_bicycle: typing.Callable[[], T_Result],
        travel_mode_pedestrian: typing.Callable[[], T_Result],
        travel_mode_public_transit: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreAccessPointProtoUnsuitableTravelModeItem.TRAVEL_MODE_MOTOR_VEHICLE:
            return travel_mode_motor_vehicle()
        if self is GeostoreAccessPointProtoUnsuitableTravelModeItem.TRAVEL_MODE_AUTO:
            return travel_mode_auto()
        if self is GeostoreAccessPointProtoUnsuitableTravelModeItem.TRAVEL_MODE_TWO_WHEELER:
            return travel_mode_two_wheeler()
        if self is GeostoreAccessPointProtoUnsuitableTravelModeItem.TRAVEL_MODE_BICYCLE:
            return travel_mode_bicycle()
        if self is GeostoreAccessPointProtoUnsuitableTravelModeItem.TRAVEL_MODE_PEDESTRIAN:
            return travel_mode_pedestrian()
        if self is GeostoreAccessPointProtoUnsuitableTravelModeItem.TRAVEL_MODE_PUBLIC_TRANSIT:
            return travel_mode_public_transit()
