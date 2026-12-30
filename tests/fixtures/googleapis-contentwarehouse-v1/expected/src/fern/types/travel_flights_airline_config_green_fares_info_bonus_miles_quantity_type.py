

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TravelFlightsAirlineConfigGreenFaresInfoBonusMilesQuantityType(enum.StrEnum):
    BONUS_MILES_QUANTITY_TYPE_UNDEFINED = "BONUS_MILES_QUANTITY_TYPE_UNDEFINED"
    ABSOLUTE = "ABSOLUTE"
    PERCENTAGE = "PERCENTAGE"

    def visit(
        self,
        bonus_miles_quantity_type_undefined: typing.Callable[[], T_Result],
        absolute: typing.Callable[[], T_Result],
        percentage: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TravelFlightsAirlineConfigGreenFaresInfoBonusMilesQuantityType.BONUS_MILES_QUANTITY_TYPE_UNDEFINED:
            return bonus_miles_quantity_type_undefined()
        if self is TravelFlightsAirlineConfigGreenFaresInfoBonusMilesQuantityType.ABSOLUTE:
            return absolute()
        if self is TravelFlightsAirlineConfigGreenFaresInfoBonusMilesQuantityType.PERCENTAGE:
            return percentage()
