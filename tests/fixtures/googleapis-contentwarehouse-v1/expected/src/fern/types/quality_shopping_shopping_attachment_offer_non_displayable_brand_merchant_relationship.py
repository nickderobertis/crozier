

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityShoppingShoppingAttachmentOfferNonDisplayableBrandMerchantRelationship(enum.StrEnum):
    """
    direct to consumer brand merchant relationship
    """

    OFFER_BRAND_MERCHANT_RELATIONSHIP_UNKNOWN = "OFFER_BRAND_MERCHANT_RELATIONSHIP_UNKNOWN"
    OFFER_BRAND_MERCHANT_RELATIONSHIP_DTC_CHANNEL = "OFFER_BRAND_MERCHANT_RELATIONSHIP_DTC_CHANNEL"
    OFFER_BRAND_MERCHANT_RELATIONSHIP_CANDIDATE_DTC_EXPERIMENT = (
        "OFFER_BRAND_MERCHANT_RELATIONSHIP_CANDIDATE_DTC_EXPERIMENT"
    )

    def visit(
        self,
        offer_brand_merchant_relationship_unknown: typing.Callable[[], T_Result],
        offer_brand_merchant_relationship_dtc_channel: typing.Callable[[], T_Result],
        offer_brand_merchant_relationship_candidate_dtc_experiment: typing.Callable[[], T_Result],
    ) -> T_Result:
        if (
            self
            is QualityShoppingShoppingAttachmentOfferNonDisplayableBrandMerchantRelationship.OFFER_BRAND_MERCHANT_RELATIONSHIP_UNKNOWN
        ):
            return offer_brand_merchant_relationship_unknown()
        if (
            self
            is QualityShoppingShoppingAttachmentOfferNonDisplayableBrandMerchantRelationship.OFFER_BRAND_MERCHANT_RELATIONSHIP_DTC_CHANNEL
        ):
            return offer_brand_merchant_relationship_dtc_channel()
        if (
            self
            is QualityShoppingShoppingAttachmentOfferNonDisplayableBrandMerchantRelationship.OFFER_BRAND_MERCHANT_RELATIONSHIP_CANDIDATE_DTC_EXPERIMENT
        ):
            return offer_brand_merchant_relationship_candidate_dtc_experiment()
