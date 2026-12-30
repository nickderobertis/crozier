

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostorePriceInfoFoodNutritionFactsNutritionFactUnit(enum.StrEnum):
    """
    Unit of the given nutrition information.
    """

    UNDEFINED_MASS_UNIT = "UNDEFINED_MASS_UNIT"
    GRAM = "GRAM"
    MILLIGRAM = "MILLIGRAM"

    def visit(
        self,
        undefined_mass_unit: typing.Callable[[], T_Result],
        gram: typing.Callable[[], T_Result],
        milligram: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostorePriceInfoFoodNutritionFactsNutritionFactUnit.UNDEFINED_MASS_UNIT:
            return undefined_mass_unit()
        if self is GeostorePriceInfoFoodNutritionFactsNutritionFactUnit.GRAM:
            return gram()
        if self is GeostorePriceInfoFoodNutritionFactsNutritionFactUnit.MILLIGRAM:
            return milligram()
