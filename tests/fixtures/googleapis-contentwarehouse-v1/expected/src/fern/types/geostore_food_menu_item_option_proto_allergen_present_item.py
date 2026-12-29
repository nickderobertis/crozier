

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreFoodMenuItemOptionProtoAllergenPresentItem(enum.StrEnum):
    ALLERGEN_DAIRY = "ALLERGEN_DAIRY"
    ALLERGEN_EGG = "ALLERGEN_EGG"
    ALLERGEN_FISH = "ALLERGEN_FISH"
    ALLERGEN_PEANUT = "ALLERGEN_PEANUT"
    ALLERGEN_SHELLFISH = "ALLERGEN_SHELLFISH"
    ALLERGEN_SOY = "ALLERGEN_SOY"
    ALLERGEN_TREE_NUT = "ALLERGEN_TREE_NUT"
    ALLERGEN_WHEAT = "ALLERGEN_WHEAT"

    def visit(
        self,
        allergen_dairy: typing.Callable[[], T_Result],
        allergen_egg: typing.Callable[[], T_Result],
        allergen_fish: typing.Callable[[], T_Result],
        allergen_peanut: typing.Callable[[], T_Result],
        allergen_shellfish: typing.Callable[[], T_Result],
        allergen_soy: typing.Callable[[], T_Result],
        allergen_tree_nut: typing.Callable[[], T_Result],
        allergen_wheat: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreFoodMenuItemOptionProtoAllergenPresentItem.ALLERGEN_DAIRY:
            return allergen_dairy()
        if self is GeostoreFoodMenuItemOptionProtoAllergenPresentItem.ALLERGEN_EGG:
            return allergen_egg()
        if self is GeostoreFoodMenuItemOptionProtoAllergenPresentItem.ALLERGEN_FISH:
            return allergen_fish()
        if self is GeostoreFoodMenuItemOptionProtoAllergenPresentItem.ALLERGEN_PEANUT:
            return allergen_peanut()
        if self is GeostoreFoodMenuItemOptionProtoAllergenPresentItem.ALLERGEN_SHELLFISH:
            return allergen_shellfish()
        if self is GeostoreFoodMenuItemOptionProtoAllergenPresentItem.ALLERGEN_SOY:
            return allergen_soy()
        if self is GeostoreFoodMenuItemOptionProtoAllergenPresentItem.ALLERGEN_TREE_NUT:
            return allergen_tree_nut()
        if self is GeostoreFoodMenuItemOptionProtoAllergenPresentItem.ALLERGEN_WHEAT:
            return allergen_wheat()
