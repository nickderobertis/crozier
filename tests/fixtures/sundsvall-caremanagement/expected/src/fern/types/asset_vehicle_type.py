

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssetVehicleType(enum.StrEnum):
    """
    Type of vehicle
    """

    CAR = "CAR"
    BOAT = "BOAT"
    MOTORCYCLE = "MOTORCYCLE"
    CARAVAN = "CARAVAN"
    MOPED = "MOPED"
    SNOWMOBILE = "SNOWMOBILE"
    OTHER = "OTHER"

    def visit(
        self,
        car: typing.Callable[[], T_Result],
        boat: typing.Callable[[], T_Result],
        motorcycle: typing.Callable[[], T_Result],
        caravan: typing.Callable[[], T_Result],
        moped: typing.Callable[[], T_Result],
        snowmobile: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssetVehicleType.CAR:
            return car()
        if self is AssetVehicleType.BOAT:
            return boat()
        if self is AssetVehicleType.MOTORCYCLE:
            return motorcycle()
        if self is AssetVehicleType.CARAVAN:
            return caravan()
        if self is AssetVehicleType.MOPED:
            return moped()
        if self is AssetVehicleType.SNOWMOBILE:
            return snowmobile()
        if self is AssetVehicleType.OTHER:
            return other()
