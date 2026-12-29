

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ShoppingWebentityShoppingAnnotationOfferAvailabilityInfoAvailability(enum.StrEnum):
    AVAILABILITY_UNKNOWN = "AVAILABILITY_UNKNOWN"
    AVAILABILITY_IN_STOCK = "AVAILABILITY_IN_STOCK"
    AVAILABILITY_LIMITED = "AVAILABILITY_LIMITED"
    AVAILABILITY_OUT_OF_STOCK = "AVAILABILITY_OUT_OF_STOCK"
    AVAILABILITY_BACKORDER = "AVAILABILITY_BACKORDER"
    AVAILABILITY_PREORDER = "AVAILABILITY_PREORDER"
    AVAILABILITY_ON_DISPLAY_TO_ORDER = "AVAILABILITY_ON_DISPLAY_TO_ORDER"

    def visit(
        self,
        availability_unknown: typing.Callable[[], T_Result],
        availability_in_stock: typing.Callable[[], T_Result],
        availability_limited: typing.Callable[[], T_Result],
        availability_out_of_stock: typing.Callable[[], T_Result],
        availability_backorder: typing.Callable[[], T_Result],
        availability_preorder: typing.Callable[[], T_Result],
        availability_on_display_to_order: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ShoppingWebentityShoppingAnnotationOfferAvailabilityInfoAvailability.AVAILABILITY_UNKNOWN:
            return availability_unknown()
        if self is ShoppingWebentityShoppingAnnotationOfferAvailabilityInfoAvailability.AVAILABILITY_IN_STOCK:
            return availability_in_stock()
        if self is ShoppingWebentityShoppingAnnotationOfferAvailabilityInfoAvailability.AVAILABILITY_LIMITED:
            return availability_limited()
        if self is ShoppingWebentityShoppingAnnotationOfferAvailabilityInfoAvailability.AVAILABILITY_OUT_OF_STOCK:
            return availability_out_of_stock()
        if self is ShoppingWebentityShoppingAnnotationOfferAvailabilityInfoAvailability.AVAILABILITY_BACKORDER:
            return availability_backorder()
        if self is ShoppingWebentityShoppingAnnotationOfferAvailabilityInfoAvailability.AVAILABILITY_PREORDER:
            return availability_preorder()
        if (
            self
            is ShoppingWebentityShoppingAnnotationOfferAvailabilityInfoAvailability.AVAILABILITY_ON_DISPLAY_TO_ORDER
        ):
            return availability_on_display_to_order()
