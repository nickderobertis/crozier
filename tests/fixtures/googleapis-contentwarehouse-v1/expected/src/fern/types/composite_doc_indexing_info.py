

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .composite_doc_indexing_info_demotion_tags_item import CompositeDocIndexingInfoDemotionTagsItem
from .composite_doc_indexing_info_freshdocs_corpora_item import CompositeDocIndexingInfoFreshdocsCorporaItem
from .crawler_changerate_url_changerate import CrawlerChangerateUrlChangerate
from .crawler_changerate_url_history import CrawlerChangerateUrlHistory
from .image_repository_video_indexing_info import ImageRepositoryVideoIndexingInfo
from .image_search_image_indexing_info import ImageSearchImageIndexingInfo
from .indexing_docjoiner_c_doc_build_info import IndexingDocjoinerCDocBuildInfo
from .indexing_signal_aggregator_url_pattern_signals import IndexingSignalAggregatorUrlPatternSignals


class CompositeDocIndexingInfo(UniversalBaseModel):
    """
    Contains information *mostly* used within indexing (e.g. not used for building the production serving shards). Most of this data is generated only in Alexandria, however there are exceptions.
    """

    cdoc_build_info: typing_extensions.Annotated[
        typing.Optional[IndexingDocjoinerCDocBuildInfo],
        FieldMetadata(alias="cdocBuildInfo"),
        pydantic.Field(
            alias="cdocBuildInfo",
            description="To hold extra info for building a final cdoc from raw cdoc and goldmine annotations.",
        ),
    ] = None
    """
    To hold extra info for building a final cdoc from raw cdoc and goldmine annotations.
    """

    content_protected: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="contentProtected"),
        pydantic.Field(
            alias="contentProtected",
            description="Whether current page is under content protection, i.e. a page has been crawled as an error page, but we preserve its last known good content and keep its crawl_status as converter.CrawlStatus::CONTENT.",
        ),
    ] = None
    """
    Whether current page is under content protection, i.e. a page has been crawled as an error page, but we preserve its last known good content and keep its crawl_status as converter.CrawlStatus::CONTENT.
    """

    convert_to_roboted_reason: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="convertToRobotedReason"),
        pydantic.Field(
            alias="convertToRobotedReason",
            description="If set, indicates that the crawl status was converted to ROBOTED for the reason specified by the enum value in converter.RobotedReasons.ConvertToRobotedReasons. See indexing/converter/proto/converter.proto for details. If unset, then the document was not converted to roboted, and if the document crawl status is ROBOTED, then the document is disallowed (at least to Google) in robots.txt.",
        ),
    ] = None
    """
    If set, indicates that the crawl status was converted to ROBOTED for the reason specified by the enum value in converter.RobotedReasons.ConvertToRobotedReasons. See indexing/converter/proto/converter.proto for details. If unset, then the document was not converted to roboted, and if the document crawl status is ROBOTED, then the document is disallowed (at least to Google) in robots.txt.
    """

    crawl_status: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="crawlStatus"),
        pydantic.Field(
            alias="crawlStatus",
            description="One of the enum values in converter.CrawlStatus.State (see indexing/converter/proto/converter.proto for details). Default is converter.CrawlStatus::CONTENT. The document is roboted if the value is converter.CrawlStatus::ROBOTED.",
        ),
    ] = None
    """
    One of the enum values in converter.CrawlStatus.State (see indexing/converter/proto/converter.proto for details). Default is converter.CrawlStatus::CONTENT. The document is roboted if the value is converter.CrawlStatus::ROBOTED.
    """

    demotion_tags: typing_extensions.Annotated[
        typing.Optional[typing.List[CompositeDocIndexingInfoDemotionTagsItem]],
        FieldMetadata(alias="demotionTags"),
        pydantic.Field(alias="demotionTags"),
    ] = None
    error_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="errorType"),
        pydantic.Field(
            alias="errorType",
            description="One of the enum values in converter.ErrorPageType (see indexing/converter/proto/error-page-detector-enum.proto for detail). Default is converter::ERROR_PAGE_NONE.",
        ),
    ] = None
    """
    One of the enum values in converter.ErrorPageType (see indexing/converter/proto/error-page-detector-enum.proto for detail). Default is converter::ERROR_PAGE_NONE.
    """

    freshdocs_corpora: typing_extensions.Annotated[
        typing.Optional[typing.List[CompositeDocIndexingInfoFreshdocsCorporaItem]],
        FieldMetadata(alias="freshdocsCorpora"),
        pydantic.Field(alias="freshdocsCorpora"),
    ] = None
    hostid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The host id of the document. Used chiefly to determine whether the document is part of a parked domain.
    """

    ie_identifier: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ieIdentifier"),
        pydantic.Field(
            alias="ieIdentifier",
            description="A short descriptive string to help identify the IE application or setup where this CDoc is generated. For example: websearch_m3 This field is for debuggability purposes.",
        ),
    ] = None
    """
    A short descriptive string to help identify the IE application or setup where this CDoc is generated. For example: websearch_m3 This field is for debuggability purposes.
    """

    image_indexing_info: typing_extensions.Annotated[
        typing.Optional[ImageSearchImageIndexingInfo],
        FieldMetadata(alias="imageIndexingInfo"),
        pydantic.Field(
            alias="imageIndexingInfo",
            description="Indexing info about images (i.e. image links missing image data, etc).",
        ),
    ] = None
    """
    Indexing info about images (i.e. image links missing image data, etc).
    """

    indexing_ts: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="indexingTs"),
        pydantic.Field(
            alias="indexingTs",
            description="The timestamp (the time since the Epoch, in microseconds) when the docjoin is exported from indexing. The main purpose of this field is to identify different versions of the same document.",
        ),
    ] = None
    """
    The timestamp (the time since the Epoch, in microseconds) when the docjoin is exported from indexing. The main purpose of this field is to identify different versions of the same document.
    """

    no_longer_canonical_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="noLongerCanonicalTimestamp"),
        pydantic.Field(
            alias="noLongerCanonicalTimestamp",
            description="If set, the timestamp in microseconds when the URL stopped being canonical. This should never be set for exported canonical documents. This field is used by dups during canonical flip, and by webmain when doc selection switched between desktop and mobile. Union respects this timestamp to prevent old doc being deleted until the new doc is picked up",
        ),
    ] = None
    """
    If set, the timestamp in microseconds when the URL stopped being canonical. This should never be set for exported canonical documents. This field is used by dups during canonical flip, and by webmain when doc selection switched between desktop and mobile. Union respects this timestamp to prevent old doc being deleted until the new doc is picked up
    """

    normalized_click_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="normalizedClickScore"),
        pydantic.Field(
            alias="normalizedClickScore",
            description="This score is calculated by re-mapping the back onto the partition's score distribution, such that the score represents the score of the equivalently ranked organically-selected document.",
        ),
    ] = None
    """
    This score is calculated by re-mapping the back onto the partition's score distribution, such that the score represents the score of the equivalently ranked organically-selected document.
    """

    primary_vertical: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="primaryVertical"),
        pydantic.Field(
            alias="primaryVertical",
            description="Vertical membership of the document. - `primary_vertical` is the vertical that initiated indexing of this document (or empty if the vertical was websearch). - `verticals` is the full list of verticals that contained this document (excluding websearch) at indexing time. `primary_vertical` may or may not be an element of `verticals` because of vertical membership skew between the ingestion time and indexing time. See go/one-indexing-for-web for more background.",
        ),
    ] = None
    """
    Vertical membership of the document. - `primary_vertical` is the vertical that initiated indexing of this document (or empty if the vertical was websearch). - `verticals` is the full list of verticals that contained this document (excluding websearch) at indexing time. `primary_vertical` may or may not be an element of `verticals` because of vertical membership skew between the ingestion time and indexing time. See go/one-indexing-for-web for more background.
    """

    raw_navboost: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="rawNavboost"),
        pydantic.Field(
            alias="rawNavboost",
            description="The raw navboost count for the canonical url without aggregating the navboost from dup urls. This field is used when building forwarding map.",
        ),
    ] = None
    """
    The raw navboost count for the canonical url without aggregating the navboost from dup urls. This field is used when building forwarding map.
    """

    row_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rowTimestamp"),
        pydantic.Field(
            alias="rowTimestamp",
            description="The timestamp (the time since the Epoch, in microseconds) to represent doc version, which is used in the downstream processing after Raffia. If it's not set, indexing_ts will be used as row_timestamp. The timestamp is generally set by reprocessing to set slightly newer indexing_ts such that the system can respect the reprocessed version to overwrite old data in storage.",
        ),
    ] = None
    """
    The timestamp (the time since the Epoch, in microseconds) to represent doc version, which is used in the downstream processing after Raffia. If it's not set, indexing_ts will be used as row_timestamp. The timestamp is generally set by reprocessing to set slightly newer indexing_ts such that the system can respect the reprocessed version to overwrite old data in storage.
    """

    selection_tier_rank: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="selectionTierRank"),
        pydantic.Field(
            alias="selectionTierRank",
            description="Selection tier rank is a language normalized score ranging from 0-1 over the serving tier (Base, Zeppelins, Landfills) for this document.",
        ),
    ] = None
    """
    Selection tier rank is a language normalized score ranging from 0-1 over the serving tier (Base, Zeppelins, Landfills) for this document.
    """

    tracing_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="tracingId"),
        pydantic.Field(
            alias="tracingId",
            description="The tracing ids is to label the version of url for url status tracking. This repeated field will carry at most 10 tracing id. See more details in go/rich-tracing-design There will be less than 2% base+uz cdocs carrying this field. The major sources of tracing ids include: * Indexing API pushed urls * Index Metrics sampling urls The tracing ids will be written into cdocs by Webmain Ramifier. The consumer of the tracing ids is Union serving notification collector see more at go/serving-notification-from-union",
        ),
    ] = None
    """
    The tracing ids is to label the version of url for url status tracking. This repeated field will carry at most 10 tracing id. See more details in go/rich-tracing-design There will be less than 2% base+uz cdocs carrying this field. The major sources of tracing ids include: * Indexing API pushed urls * Index Metrics sampling urls The tracing ids will be written into cdocs by Webmain Ramifier. The consumer of the tracing ids is Union serving notification collector see more at go/serving-notification-from-union
    """

    url_changerate: typing_extensions.Annotated[
        typing.Optional[CrawlerChangerateUrlChangerate],
        FieldMetadata(alias="urlChangerate"),
        pydantic.Field(
            alias="urlChangerate",
            description="Changerate information for this doc (see crawler/changerate/changerate.proto for details).",
        ),
    ] = None
    """
    Changerate information for this doc (see crawler/changerate/changerate.proto for details).
    """

    url_history: typing_extensions.Annotated[
        typing.Optional[CrawlerChangerateUrlHistory],
        FieldMetadata(alias="urlHistory"),
        pydantic.Field(
            alias="urlHistory",
            description="Url change history for this doc (see crawler/changerate/changerate.proto for details). Note if a doc has more than 20 changes, we only keep the last 20 changes here to avoid adding to much data in its docjoin.",
        ),
    ] = None
    """
    Url change history for this doc (see crawler/changerate/changerate.proto for details). Note if a doc has more than 20 changes, we only keep the last 20 changes here to avoid adding to much data in its docjoin.
    """

    url_pattern_signals: typing_extensions.Annotated[
        typing.Optional[IndexingSignalAggregatorUrlPatternSignals],
        FieldMetadata(alias="urlPatternSignals"),
        pydantic.Field(
            alias="urlPatternSignals",
            description="UrlPatternSignals for this doc, used to compute document score in LTG (see indexing/signal_aggregator/proto/signal-aggregator.proto for details).",
        ),
    ] = None
    """
    UrlPatternSignals for this doc, used to compute document score in LTG (see indexing/signal_aggregator/proto/signal-aggregator.proto for details).
    """

    verticals: typing.Optional[typing.List[str]] = None
    video_indexing_info: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryVideoIndexingInfo],
        FieldMetadata(alias="videoIndexingInfo"),
        pydantic.Field(alias="videoIndexingInfo", description="Indexing info about videos."),
    ] = None
    """
    Indexing info about videos.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
