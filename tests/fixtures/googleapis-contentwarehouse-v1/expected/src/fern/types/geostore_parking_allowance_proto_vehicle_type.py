

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreParkingAllowanceProtoVehicleType(enum.StrEnum):
    """
    Restrictions on which vehicle type(s) the allowance applies to. By default, the allowance applies to any vehicle types.
    """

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
        if self is GeostoreParkingAllowanceProtoVehicleType.ANY:
            return any()
        if self is GeostoreParkingAllowanceProtoVehicleType.CAR:
            return car()
        if self is GeostoreParkingAllowanceProtoVehicleType.MOTORCYCLE:
            return motorcycle()
        if self is GeostoreParkingAllowanceProtoVehicleType.TRUCK:
            return truck()
