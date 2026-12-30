

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VehicleBatteryMaterial(enum.StrEnum):
    """
    Battery material - here we choose to use an enumeration instead
    of a choice with cases as the choice is very simple with no qualifiers
    """

    LITHIUM_ION = "lithium-ion"
    LITHIUM_POLYMER = "lithium-polymer"
    OTHER = "other"

    def visit(
        self,
        lithium_ion: typing.Callable[[], T_Result],
        lithium_polymer: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VehicleBatteryMaterial.LITHIUM_ION:
            return lithium_ion()
        if self is VehicleBatteryMaterial.LITHIUM_POLYMER:
            return lithium_polymer()
        if self is VehicleBatteryMaterial.OTHER:
            return other()
