

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class MarketplaceListingUpdatePricingType(enum.StrEnum):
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
        if self is MarketplaceListingUpdatePricingType.FREE:
            return free()
        if self is MarketplaceListingUpdatePricingType.PAID:
            return paid()
        if self is MarketplaceListingUpdatePricingType.FREEMIUM:
            return freemium()
        if self is MarketplaceListingUpdatePricingType.CONTACT_US:
            return contact_us()
