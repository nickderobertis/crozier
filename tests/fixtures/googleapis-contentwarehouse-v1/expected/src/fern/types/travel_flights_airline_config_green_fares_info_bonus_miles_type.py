

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TravelFlightsAirlineConfigGreenFaresInfoBonusMilesType(enum.StrEnum):
    BONUS_MILES_TYPE_UNDEFINED = "BONUS_MILES_TYPE_UNDEFINED"
    MILES = "MILES"
    POINTS = "POINTS"

    def visit(
        self,
        bonus_miles_type_undefined: typing.Callable[[], T_Result],
        miles: typing.Callable[[], T_Result],
        points: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TravelFlightsAirlineConfigGreenFaresInfoBonusMilesType.BONUS_MILES_TYPE_UNDEFINED:
            return bonus_miles_type_undefined()
        if self is TravelFlightsAirlineConfigGreenFaresInfoBonusMilesType.MILES:
            return miles()
        if self is TravelFlightsAirlineConfigGreenFaresInfoBonusMilesType.POINTS:
            return points()
