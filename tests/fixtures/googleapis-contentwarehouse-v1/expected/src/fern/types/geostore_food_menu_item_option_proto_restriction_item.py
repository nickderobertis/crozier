

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreFoodMenuItemOptionProtoRestrictionItem(enum.StrEnum):
    DIET_HALAL = "DIET_HALAL"
    DIET_KOSHER = "DIET_KOSHER"
    DIET_ORGANIC = "DIET_ORGANIC"
    DIET_VEGAN = "DIET_VEGAN"
    DIET_VEGETARIAN = "DIET_VEGETARIAN"

    def visit(
        self,
        diet_halal: typing.Callable[[], T_Result],
        diet_kosher: typing.Callable[[], T_Result],
        diet_organic: typing.Callable[[], T_Result],
        diet_vegan: typing.Callable[[], T_Result],
        diet_vegetarian: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreFoodMenuItemOptionProtoRestrictionItem.DIET_HALAL:
            return diet_halal()
        if self is GeostoreFoodMenuItemOptionProtoRestrictionItem.DIET_KOSHER:
            return diet_kosher()
        if self is GeostoreFoodMenuItemOptionProtoRestrictionItem.DIET_ORGANIC:
            return diet_organic()
        if self is GeostoreFoodMenuItemOptionProtoRestrictionItem.DIET_VEGAN:
            return diet_vegan()
        if self is GeostoreFoodMenuItemOptionProtoRestrictionItem.DIET_VEGETARIAN:
            return diet_vegetarian()
