

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingEmbeddedContentFetchUrlResponseMetadataAdsResourceType(enum.StrEnum):
    ADS_TYPE_UNKNOWN = "ADS_TYPE_UNKNOWN"
    ADS_TYPE_NON_ADS = "ADS_TYPE_NON_ADS"
    ADS_TYPE_PATTERN = "ADS_TYPE_PATTERN"
    ADS_TYPE_CENTERPIECE_ADS_MATCHER = "ADS_TYPE_CENTERPIECE_ADS_MATCHER"

    def visit(
        self,
        ads_type_unknown: typing.Callable[[], T_Result],
        ads_type_non_ads: typing.Callable[[], T_Result],
        ads_type_pattern: typing.Callable[[], T_Result],
        ads_type_centerpiece_ads_matcher: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingEmbeddedContentFetchUrlResponseMetadataAdsResourceType.ADS_TYPE_UNKNOWN:
            return ads_type_unknown()
        if self is IndexingEmbeddedContentFetchUrlResponseMetadataAdsResourceType.ADS_TYPE_NON_ADS:
            return ads_type_non_ads()
        if self is IndexingEmbeddedContentFetchUrlResponseMetadataAdsResourceType.ADS_TYPE_PATTERN:
            return ads_type_pattern()
        if self is IndexingEmbeddedContentFetchUrlResponseMetadataAdsResourceType.ADS_TYPE_CENTERPIECE_ADS_MATCHER:
            return ads_type_centerpiece_ads_matcher()
