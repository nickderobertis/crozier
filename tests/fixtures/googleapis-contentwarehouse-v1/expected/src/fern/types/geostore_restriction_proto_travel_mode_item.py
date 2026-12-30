

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreRestrictionProtoTravelModeItem(enum.StrEnum):
    TRAVEL_ANY = "TRAVEL_ANY"
    TRAVEL_MOTOR_VEHICLE = "TRAVEL_MOTOR_VEHICLE"
    TRAVEL_AUTO = "TRAVEL_AUTO"
    TRAVEL_CARPOOL = "TRAVEL_CARPOOL"
    TRAVEL_MOTORCYCLE = "TRAVEL_MOTORCYCLE"
    TRAVEL_BUS = "TRAVEL_BUS"
    TRAVEL_TRUCK = "TRAVEL_TRUCK"
    TRAVEL_DELIVERY = "TRAVEL_DELIVERY"
    TRAVEL_TAXI = "TRAVEL_TAXI"
    TRAVEL_EMERGENCY = "TRAVEL_EMERGENCY"
    TRAVEL_THROUGH_TRAFFIC = "TRAVEL_THROUGH_TRAFFIC"
    TRAVEL_AUTONOMOUS_VEHICLE = "TRAVEL_AUTONOMOUS_VEHICLE"
    TRAVEL_PEDESTRIAN = "TRAVEL_PEDESTRIAN"
    TRAVEL_BICYCLE = "TRAVEL_BICYCLE"

    def visit(
        self,
        travel_any: typing.Callable[[], T_Result],
        travel_motor_vehicle: typing.Callable[[], T_Result],
        travel_auto: typing.Callable[[], T_Result],
        travel_carpool: typing.Callable[[], T_Result],
        travel_motorcycle: typing.Callable[[], T_Result],
        travel_bus: typing.Callable[[], T_Result],
        travel_truck: typing.Callable[[], T_Result],
        travel_delivery: typing.Callable[[], T_Result],
        travel_taxi: typing.Callable[[], T_Result],
        travel_emergency: typing.Callable[[], T_Result],
        travel_through_traffic: typing.Callable[[], T_Result],
        travel_autonomous_vehicle: typing.Callable[[], T_Result],
        travel_pedestrian: typing.Callable[[], T_Result],
        travel_bicycle: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreRestrictionProtoTravelModeItem.TRAVEL_ANY:
            return travel_any()
        if self is GeostoreRestrictionProtoTravelModeItem.TRAVEL_MOTOR_VEHICLE:
            return travel_motor_vehicle()
        if self is GeostoreRestrictionProtoTravelModeItem.TRAVEL_AUTO:
            return travel_auto()
        if self is GeostoreRestrictionProtoTravelModeItem.TRAVEL_CARPOOL:
            return travel_carpool()
        if self is GeostoreRestrictionProtoTravelModeItem.TRAVEL_MOTORCYCLE:
            return travel_motorcycle()
        if self is GeostoreRestrictionProtoTravelModeItem.TRAVEL_BUS:
            return travel_bus()
        if self is GeostoreRestrictionProtoTravelModeItem.TRAVEL_TRUCK:
            return travel_truck()
        if self is GeostoreRestrictionProtoTravelModeItem.TRAVEL_DELIVERY:
            return travel_delivery()
        if self is GeostoreRestrictionProtoTravelModeItem.TRAVEL_TAXI:
            return travel_taxi()
        if self is GeostoreRestrictionProtoTravelModeItem.TRAVEL_EMERGENCY:
            return travel_emergency()
        if self is GeostoreRestrictionProtoTravelModeItem.TRAVEL_THROUGH_TRAFFIC:
            return travel_through_traffic()
        if self is GeostoreRestrictionProtoTravelModeItem.TRAVEL_AUTONOMOUS_VEHICLE:
            return travel_autonomous_vehicle()
        if self is GeostoreRestrictionProtoTravelModeItem.TRAVEL_PEDESTRIAN:
            return travel_pedestrian()
        if self is GeostoreRestrictionProtoTravelModeItem.TRAVEL_BICYCLE:
            return travel_bicycle()
