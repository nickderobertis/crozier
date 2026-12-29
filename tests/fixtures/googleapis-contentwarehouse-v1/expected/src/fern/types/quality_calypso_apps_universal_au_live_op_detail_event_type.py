

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityCalypsoAppsUniversalAuLiveOpDetailEventType(enum.StrEnum):
    """
    [REQUIRED] type of live op event.
    """

    TYPE_UNKNOWN = "TYPE_UNKNOWN"
    MAJOR_UPDATE = "MAJOR_UPDATE"
    SALE = "SALE"
    EVENT = "EVENT"
    CROSSOVER = "CROSSOVER"
    PRE_REG_UPDATE = "PRE_REG_UPDATE"
    LOYALTY = "LOYALTY"
    FIRST_PARTY_PROMOTION = "FIRST_PARTY_PROMOTION"
    AUTO_GENERATED_SALE = "AUTO_GENERATED_SALE"
    NEW_RELEASE = "NEW_RELEASE"
    IAP_SKU_SALE = "IAP_SKU_SALE"
    OFFER = "OFFER"
    IAP_SKU_DEALS = "IAP_SKU_DEALS"
    FEATURED_PRODUCTS = "FEATURED_PRODUCTS"
    PLAY_PASS = "PLAY_PASS"

    def visit(
        self,
        type_unknown: typing.Callable[[], T_Result],
        major_update: typing.Callable[[], T_Result],
        sale: typing.Callable[[], T_Result],
        event: typing.Callable[[], T_Result],
        crossover: typing.Callable[[], T_Result],
        pre_reg_update: typing.Callable[[], T_Result],
        loyalty: typing.Callable[[], T_Result],
        first_party_promotion: typing.Callable[[], T_Result],
        auto_generated_sale: typing.Callable[[], T_Result],
        new_release: typing.Callable[[], T_Result],
        iap_sku_sale: typing.Callable[[], T_Result],
        offer: typing.Callable[[], T_Result],
        iap_sku_deals: typing.Callable[[], T_Result],
        featured_products: typing.Callable[[], T_Result],
        play_pass: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityCalypsoAppsUniversalAuLiveOpDetailEventType.TYPE_UNKNOWN:
            return type_unknown()
        if self is QualityCalypsoAppsUniversalAuLiveOpDetailEventType.MAJOR_UPDATE:
            return major_update()
        if self is QualityCalypsoAppsUniversalAuLiveOpDetailEventType.SALE:
            return sale()
        if self is QualityCalypsoAppsUniversalAuLiveOpDetailEventType.EVENT:
            return event()
        if self is QualityCalypsoAppsUniversalAuLiveOpDetailEventType.CROSSOVER:
            return crossover()
        if self is QualityCalypsoAppsUniversalAuLiveOpDetailEventType.PRE_REG_UPDATE:
            return pre_reg_update()
        if self is QualityCalypsoAppsUniversalAuLiveOpDetailEventType.LOYALTY:
            return loyalty()
        if self is QualityCalypsoAppsUniversalAuLiveOpDetailEventType.FIRST_PARTY_PROMOTION:
            return first_party_promotion()
        if self is QualityCalypsoAppsUniversalAuLiveOpDetailEventType.AUTO_GENERATED_SALE:
            return auto_generated_sale()
        if self is QualityCalypsoAppsUniversalAuLiveOpDetailEventType.NEW_RELEASE:
            return new_release()
        if self is QualityCalypsoAppsUniversalAuLiveOpDetailEventType.IAP_SKU_SALE:
            return iap_sku_sale()
        if self is QualityCalypsoAppsUniversalAuLiveOpDetailEventType.OFFER:
            return offer()
        if self is QualityCalypsoAppsUniversalAuLiveOpDetailEventType.IAP_SKU_DEALS:
            return iap_sku_deals()
        if self is QualityCalypsoAppsUniversalAuLiveOpDetailEventType.FEATURED_PRODUCTS:
            return featured_products()
        if self is QualityCalypsoAppsUniversalAuLiveOpDetailEventType.PLAY_PASS:
            return play_pass()
