

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingLocalBusinessTypeVehicleTypeItem(enum.StrEnum):
    VEHICLE_TYPE_ANY = "VEHICLE_TYPE_ANY"
    VEHICLE_TYPE_RAIL = "VEHICLE_TYPE_RAIL"
    VEHICLE_TYPE_METRO_RAIL = "VEHICLE_TYPE_METRO_RAIL"
    VEHICLE_TYPE_SUBWAY = "VEHICLE_TYPE_SUBWAY"
    VEHICLE_TYPE_TRAM = "VEHICLE_TYPE_TRAM"
    VEHICLE_TYPE_MONORAIL = "VEHICLE_TYPE_MONORAIL"
    VEHICLE_TYPE_HEAVY_RAIL = "VEHICLE_TYPE_HEAVY_RAIL"
    VEHICLE_TYPE_COMMUTER_TRAIN = "VEHICLE_TYPE_COMMUTER_TRAIN"
    VEHICLE_TYPE_HIGH_SPEED_TRAIN = "VEHICLE_TYPE_HIGH_SPEED_TRAIN"
    VEHICLE_TYPE_LONG_DISTANCE_TRAIN = "VEHICLE_TYPE_LONG_DISTANCE_TRAIN"
    VEHICLE_TYPE_BUS = "VEHICLE_TYPE_BUS"
    VEHICLE_TYPE_INTERCITY_BUS = "VEHICLE_TYPE_INTERCITY_BUS"
    VEHICLE_TYPE_TROLLEYBUS = "VEHICLE_TYPE_TROLLEYBUS"
    VEHICLE_TYPE_SHARE_TAXI = "VEHICLE_TYPE_SHARE_TAXI"
    VEHICLE_TYPE_FERRY = "VEHICLE_TYPE_FERRY"
    VEHICLE_TYPE_CABLE_CAR = "VEHICLE_TYPE_CABLE_CAR"
    VEHICLE_TYPE_GONDOLA_LIFT = "VEHICLE_TYPE_GONDOLA_LIFT"
    VEHICLE_TYPE_FUNICULAR = "VEHICLE_TYPE_FUNICULAR"
    VEHICLE_TYPE_SPECIAL = "VEHICLE_TYPE_SPECIAL"
    VEHICLE_TYPE_HORSE_CARRIAGE = "VEHICLE_TYPE_HORSE_CARRIAGE"
    VEHICLE_TYPE_AIRPLANE = "VEHICLE_TYPE_AIRPLANE"

    def visit(
        self,
        vehicle_type_any: typing.Callable[[], T_Result],
        vehicle_type_rail: typing.Callable[[], T_Result],
        vehicle_type_metro_rail: typing.Callable[[], T_Result],
        vehicle_type_subway: typing.Callable[[], T_Result],
        vehicle_type_tram: typing.Callable[[], T_Result],
        vehicle_type_monorail: typing.Callable[[], T_Result],
        vehicle_type_heavy_rail: typing.Callable[[], T_Result],
        vehicle_type_commuter_train: typing.Callable[[], T_Result],
        vehicle_type_high_speed_train: typing.Callable[[], T_Result],
        vehicle_type_long_distance_train: typing.Callable[[], T_Result],
        vehicle_type_bus: typing.Callable[[], T_Result],
        vehicle_type_intercity_bus: typing.Callable[[], T_Result],
        vehicle_type_trolleybus: typing.Callable[[], T_Result],
        vehicle_type_share_taxi: typing.Callable[[], T_Result],
        vehicle_type_ferry: typing.Callable[[], T_Result],
        vehicle_type_cable_car: typing.Callable[[], T_Result],
        vehicle_type_gondola_lift: typing.Callable[[], T_Result],
        vehicle_type_funicular: typing.Callable[[], T_Result],
        vehicle_type_special: typing.Callable[[], T_Result],
        vehicle_type_horse_carriage: typing.Callable[[], T_Result],
        vehicle_type_airplane: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingLocalBusinessTypeVehicleTypeItem.VEHICLE_TYPE_ANY:
            return vehicle_type_any()
        if self is NlpSemanticParsingLocalBusinessTypeVehicleTypeItem.VEHICLE_TYPE_RAIL:
            return vehicle_type_rail()
        if self is NlpSemanticParsingLocalBusinessTypeVehicleTypeItem.VEHICLE_TYPE_METRO_RAIL:
            return vehicle_type_metro_rail()
        if self is NlpSemanticParsingLocalBusinessTypeVehicleTypeItem.VEHICLE_TYPE_SUBWAY:
            return vehicle_type_subway()
        if self is NlpSemanticParsingLocalBusinessTypeVehicleTypeItem.VEHICLE_TYPE_TRAM:
            return vehicle_type_tram()
        if self is NlpSemanticParsingLocalBusinessTypeVehicleTypeItem.VEHICLE_TYPE_MONORAIL:
            return vehicle_type_monorail()
        if self is NlpSemanticParsingLocalBusinessTypeVehicleTypeItem.VEHICLE_TYPE_HEAVY_RAIL:
            return vehicle_type_heavy_rail()
        if self is NlpSemanticParsingLocalBusinessTypeVehicleTypeItem.VEHICLE_TYPE_COMMUTER_TRAIN:
            return vehicle_type_commuter_train()
        if self is NlpSemanticParsingLocalBusinessTypeVehicleTypeItem.VEHICLE_TYPE_HIGH_SPEED_TRAIN:
            return vehicle_type_high_speed_train()
        if self is NlpSemanticParsingLocalBusinessTypeVehicleTypeItem.VEHICLE_TYPE_LONG_DISTANCE_TRAIN:
            return vehicle_type_long_distance_train()
        if self is NlpSemanticParsingLocalBusinessTypeVehicleTypeItem.VEHICLE_TYPE_BUS:
            return vehicle_type_bus()
        if self is NlpSemanticParsingLocalBusinessTypeVehicleTypeItem.VEHICLE_TYPE_INTERCITY_BUS:
            return vehicle_type_intercity_bus()
        if self is NlpSemanticParsingLocalBusinessTypeVehicleTypeItem.VEHICLE_TYPE_TROLLEYBUS:
            return vehicle_type_trolleybus()
        if self is NlpSemanticParsingLocalBusinessTypeVehicleTypeItem.VEHICLE_TYPE_SHARE_TAXI:
            return vehicle_type_share_taxi()
        if self is NlpSemanticParsingLocalBusinessTypeVehicleTypeItem.VEHICLE_TYPE_FERRY:
            return vehicle_type_ferry()
        if self is NlpSemanticParsingLocalBusinessTypeVehicleTypeItem.VEHICLE_TYPE_CABLE_CAR:
            return vehicle_type_cable_car()
        if self is NlpSemanticParsingLocalBusinessTypeVehicleTypeItem.VEHICLE_TYPE_GONDOLA_LIFT:
            return vehicle_type_gondola_lift()
        if self is NlpSemanticParsingLocalBusinessTypeVehicleTypeItem.VEHICLE_TYPE_FUNICULAR:
            return vehicle_type_funicular()
        if self is NlpSemanticParsingLocalBusinessTypeVehicleTypeItem.VEHICLE_TYPE_SPECIAL:
            return vehicle_type_special()
        if self is NlpSemanticParsingLocalBusinessTypeVehicleTypeItem.VEHICLE_TYPE_HORSE_CARRIAGE:
            return vehicle_type_horse_carriage()
        if self is NlpSemanticParsingLocalBusinessTypeVehicleTypeItem.VEHICLE_TYPE_AIRPLANE:
            return vehicle_type_airplane()
