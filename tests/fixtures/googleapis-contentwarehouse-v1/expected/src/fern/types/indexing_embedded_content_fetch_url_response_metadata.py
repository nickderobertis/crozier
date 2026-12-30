

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_converter_robots_info import IndexingConverterRobotsInfo
from .indexing_embedded_content_fetch_url_response_metadata_ads_resource_type import (
    IndexingEmbeddedContentFetchUrlResponseMetadataAdsResourceType,
)
from .indexing_embedded_content_fetch_url_response_metadata_critical_resource_type import (
    IndexingEmbeddedContentFetchUrlResponseMetadataCriticalResourceType,
)


class IndexingEmbeddedContentFetchUrlResponseMetadata(UniversalBaseModel):
    """
    Capsulate all metadata annotated from fetch server. This message will typically go through: - EmbeddedContentFetcher, or - EmbeddedLinkGetter-> DenormalizedContent -> ContentStore. And finally deposit in referenced_resources and link_info.
    """

    ads_resource_type: typing_extensions.Annotated[
        typing.Optional[IndexingEmbeddedContentFetchUrlResponseMetadataAdsResourceType],
        FieldMetadata(alias="adsResourceType"),
        pydantic.Field(alias="adsResourceType"),
    ] = None
    crawl_status: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="crawlStatus"),
        pydantic.Field(
            alias="crawlStatus",
            description="The field always exists, and has four options: UNKNOWN, CONTENT, ROBOTED and ERROR, which are defined in indexing.converter.CrawlStatus.",
        ),
    ] = None
    """
    The field always exists, and has four options: UNKNOWN, CONTENT, ROBOTED and ERROR, which are defined in indexing.converter.CrawlStatus.
    """

    critical_resource_type: typing_extensions.Annotated[
        typing.Optional[IndexingEmbeddedContentFetchUrlResponseMetadataCriticalResourceType],
        FieldMetadata(alias="criticalResourceType"),
        pydantic.Field(alias="criticalResourceType"),
    ] = None
    fetch_with_smartphone_ua: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="fetchWithSmartphoneUa"),
        pydantic.Field(
            alias="fetchWithSmartphoneUa", description="True if the response is fetched with SMARTPHONE user agent."
        ),
    ] = None
    """
    True if the response is fetched with SMARTPHONE user agent.
    """

    is_ads_resource: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isAdsResource"), pydantic.Field(alias="isAdsResource")
    ] = None
    is_critical_resource: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isCriticalResource"), pydantic.Field(alias="isCriticalResource")
    ] = None
    is_trivial_resource: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isTrivialResource"), pydantic.Field(alias="isTrivialResource")
    ] = None
    num_trawler_fetches: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numTrawlerFetches"),
        pydantic.Field(
            alias="numTrawlerFetches",
            description="Number of trawler fetches while fetching this URL. In most cases, this number will be 0 or 1.",
        ),
    ] = None
    """
    Number of trawler fetches while fetching this URL. In most cases, this number will be 0 or 1.
    """

    rewrite_method: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rewriteMethod"),
        pydantic.Field(alias="rewriteMethod", description="Used for logging purposes only here."),
    ] = None
    """
    Used for logging purposes only here.
    """

    robots_info: typing_extensions.Annotated[
        typing.Optional[IndexingConverterRobotsInfo],
        FieldMetadata(alias="robotsInfo"),
        pydantic.Field(
            alias="robotsInfo",
            description="Note that this robots_info should only be used for noindex_reason and will only be present for TARGET_MAIN_FRAME / TARGET_SUBFRAME fetches.",
        ),
    ] = None
    """
    Note that this robots_info should only be used for noindex_reason and will only be present for TARGET_MAIN_FRAME / TARGET_SUBFRAME fetches.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
