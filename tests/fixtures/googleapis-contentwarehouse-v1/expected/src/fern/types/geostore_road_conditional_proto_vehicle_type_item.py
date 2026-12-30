

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreRoadConditionalProtoVehicleTypeItem(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    ANY = "ANY"
    CAR = "CAR"
    MOTORCYCLE = "MOTORCYCLE"
    TRUCK = "TRUCK"
    BUS = "BUS"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        any: typing.Callable[[], T_Result],
        car: typing.Callable[[], T_Result],
        motorcycle: typing.Callable[[], T_Result],
        truck: typing.Callable[[], T_Result],
        bus: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreRoadConditionalProtoVehicleTypeItem.UNKNOWN:
            return unknown()
        if self is GeostoreRoadConditionalProtoVehicleTypeItem.ANY:
            return any()
        if self is GeostoreRoadConditionalProtoVehicleTypeItem.CAR:
            return car()
        if self is GeostoreRoadConditionalProtoVehicleTypeItem.MOTORCYCLE:
            return motorcycle()
        if self is GeostoreRoadConditionalProtoVehicleTypeItem.TRUCK:
            return truck()
        if self is GeostoreRoadConditionalProtoVehicleTypeItem.BUS:
            return bus()
