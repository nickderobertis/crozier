

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityActionsReminderLocationCategoryInfoLocationCategory(enum.StrEnum):
    UNKNOWN_CATEGORY = "UNKNOWN_CATEGORY"
    GROCERY_STORES = "GROCERY_STORES"
    ELECTRONICS_STORES = "ELECTRONICS_STORES"
    HARDWARE_STORES = "HARDWARE_STORES"
    PET_STORES = "PET_STORES"
    PHARMACIES = "PHARMACIES"
    SHOPPING_CENTERS = "SHOPPING_CENTERS"
    SPORTING_GOODS_STORES = "SPORTING_GOODS_STORES"
    TOY_STORES = "TOY_STORES"

    def visit(
        self,
        unknown_category: typing.Callable[[], T_Result],
        grocery_stores: typing.Callable[[], T_Result],
        electronics_stores: typing.Callable[[], T_Result],
        hardware_stores: typing.Callable[[], T_Result],
        pet_stores: typing.Callable[[], T_Result],
        pharmacies: typing.Callable[[], T_Result],
        shopping_centers: typing.Callable[[], T_Result],
        sporting_goods_stores: typing.Callable[[], T_Result],
        toy_stores: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityActionsReminderLocationCategoryInfoLocationCategory.UNKNOWN_CATEGORY:
            return unknown_category()
        if self is QualityActionsReminderLocationCategoryInfoLocationCategory.GROCERY_STORES:
            return grocery_stores()
        if self is QualityActionsReminderLocationCategoryInfoLocationCategory.ELECTRONICS_STORES:
            return electronics_stores()
        if self is QualityActionsReminderLocationCategoryInfoLocationCategory.HARDWARE_STORES:
            return hardware_stores()
        if self is QualityActionsReminderLocationCategoryInfoLocationCategory.PET_STORES:
            return pet_stores()
        if self is QualityActionsReminderLocationCategoryInfoLocationCategory.PHARMACIES:
            return pharmacies()
        if self is QualityActionsReminderLocationCategoryInfoLocationCategory.SHOPPING_CENTERS:
            return shopping_centers()
        if self is QualityActionsReminderLocationCategoryInfoLocationCategory.SPORTING_GOODS_STORES:
            return sporting_goods_stores()
        if self is QualityActionsReminderLocationCategoryInfoLocationCategory.TOY_STORES:
            return toy_stores()
