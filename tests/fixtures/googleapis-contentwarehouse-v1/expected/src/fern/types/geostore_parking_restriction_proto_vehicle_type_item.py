

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreParkingRestrictionProtoVehicleTypeItem(enum.StrEnum):
    ANY = "ANY"
    CAR = "CAR"
    MOTORCYCLE = "MOTORCYCLE"
    TRUCK = "TRUCK"

    def visit(
        self,
        any: typing.Callable[[], T_Result],
        car: typing.Callable[[], T_Result],
        motorcycle: typing.Callable[[], T_Result],
        truck: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreParkingRestrictionProtoVehicleTypeItem.ANY:
            return any()
        if self is GeostoreParkingRestrictionProtoVehicleTypeItem.CAR:
            return car()
        if self is GeostoreParkingRestrictionProtoVehicleTypeItem.MOTORCYCLE:
            return motorcycle()
        if self is GeostoreParkingRestrictionProtoVehicleTypeItem.TRUCK:
            return truck()
