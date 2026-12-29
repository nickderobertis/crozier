

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostorePriceInfoFoodNutritionFactsCaloriesFactUnit(enum.StrEnum):
    """
    Unit of the given calories information.
    """

    UNDEFINED_ENERGY_UNIT = "UNDEFINED_ENERGY_UNIT"
    CALORIE = "CALORIE"
    JOULE = "JOULE"

    def visit(
        self,
        undefined_energy_unit: typing.Callable[[], T_Result],
        calorie: typing.Callable[[], T_Result],
        joule: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostorePriceInfoFoodNutritionFactsCaloriesFactUnit.UNDEFINED_ENERGY_UNIT:
            return undefined_energy_unit()
        if self is GeostorePriceInfoFoodNutritionFactsCaloriesFactUnit.CALORIE:
            return calorie()
        if self is GeostorePriceInfoFoodNutritionFactsCaloriesFactUnit.JOULE:
            return joule()
