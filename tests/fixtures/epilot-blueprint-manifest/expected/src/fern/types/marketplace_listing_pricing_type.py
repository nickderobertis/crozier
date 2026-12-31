

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MarketplaceListingPricingType(enum.StrEnum):
    FREE = "free"
    PAID = "paid"
    FREEMIUM = "freemium"
    CONTACT_US = "contact_us"

    def visit(
        self,
        free: typing.Callable[[], T_Result],
        paid: typing.Callable[[], T_Result],
        freemium: typing.Callable[[], T_Result],
        contact_us: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MarketplaceListingPricingType.FREE:
            return free()
        if self is MarketplaceListingPricingType.PAID:
            return paid()
        if self is MarketplaceListingPricingType.FREEMIUM:
            return freemium()
        if self is MarketplaceListingPricingType.CONTACT_US:
            return contact_us()
