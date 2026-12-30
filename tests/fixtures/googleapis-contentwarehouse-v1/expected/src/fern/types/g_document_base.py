

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .g_document_base_content import GDocumentBaseContent
from .g_document_base_directory import GDocumentBaseDirectory
from .g_document_base_original_content import GDocumentBaseOriginalContent
from .indexing_crawler_id_serving_document_identifier import IndexingCrawlerIdServingDocumentIdentifier
from .localsearch_doc_info import LocalsearchDocInfo
from .ocean_doc_info import OceanDocInfo
from .science_citation import ScienceCitation


class GDocumentBase(UniversalBaseModel):
    """
    Next id: 127
    """

    content_expiry_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ContentExpiryTime"),
        pydantic.Field(alias="ContentExpiryTime", description="unix secs from epoch"),
    ] = None
    """
    unix secs from epoch
    """

    display_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DisplayUrl"),
        pydantic.Field(
            alias="DisplayUrl",
            description="Sometimes the URL displayed in search results should be different from what gets indexed (e.g. in enterprise, content management systems). If this value is not set, we default to the regular URL.",
        ),
    ] = None
    """
    Sometimes the URL displayed in search results should be different from what gets indexed (e.g. in enterprise, content management systems). If this value is not set, we default to the regular URL.
    """

    doc_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DocId"),
        pydantic.Field(
            alias="DocId",
            description="64-bit docid of the document (usually fingerprint of URL, but not always). WARNING: This does NOT uniquely identify a document ANYMORE. For a unique identifier across all documents in production please refer to the field 'id().key()' listed above.",
        ),
    ] = None
    """
    64-bit docid of the document (usually fingerprint of URL, but not always). WARNING: This does NOT uniquely identify a document ANYMORE. For a unique identifier across all documents in production please refer to the field 'id().key()' listed above.
    """

    external_feed_metadata: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ExternalFeedMetadata"), pydantic.Field(alias="ExternalFeedMetadata")
    ] = None
    external_http_metadata: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ExternalHttpMetadata"),
        pydantic.Field(
            alias="ExternalHttpMetadata",
            description="Enterprise-specific external metadata. See http://engdoc/eng/designdocs/enterprise/enterprise_indexing_metadata.html",
        ),
    ] = None
    """
    Enterprise-specific external metadata. See http://engdoc/eng/designdocs/enterprise/enterprise_indexing_metadata.html
    """

    filter_for_safe_search: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="FilterForSafeSearch"),
        pydantic.Field(
            alias="FilterForSafeSearch", description="Deprecated, do not use, this field is not populated since 2012."
        ),
    ] = None
    """
    Deprecated, do not use, this field is not populated since 2012.
    """

    ip_addr: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="IPAddr"),
        pydantic.Field(alias="IPAddr", description="IP addr in binary (allows for IPv6)"),
    ] = None
    """
    IP addr in binary (allows for IPv6)
    """

    no_archive_reason: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="NoArchiveReason"), pydantic.Field(alias="NoArchiveReason")
    ] = None
    no_follow_reason: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="NoFollowReason"), pydantic.Field(alias="NoFollowReason")
    ] = None
    no_image_index_reason: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="NoImageIndexReason"), pydantic.Field(alias="NoImageIndexReason")
    ] = None
    no_imageframe_overlay_reason: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="NoImageframeOverlayReason"),
        pydantic.Field(alias="NoImageframeOverlayReason"),
    ] = None
    no_index_reason: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="NoIndexReason"),
        pydantic.Field(
            alias="NoIndexReason",
            description="When these reasons are set to a non zero value, the document should not be indexed, or show a snippet, or show a cache, etc. These reasons are bit maps of indexing.converter.RobotsInfo.RobotedReasons enum values reflecting the places where the restriction was found.",
        ),
    ] = None
    """
    When these reasons are set to a non zero value, the document should not be indexed, or show a snippet, or show a cache, etc. These reasons are bit maps of indexing.converter.RobotsInfo.RobotedReasons enum values reflecting the places where the restriction was found.
    """

    no_preview_reason: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="NoPreviewReason"), pydantic.Field(alias="NoPreviewReason")
    ] = None
    no_snippet_reason: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="NoSnippetReason"), pydantic.Field(alias="NoSnippetReason")
    ] = None
    no_translate_reason: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="NoTranslateReason"), pydantic.Field(alias="NoTranslateReason")
    ] = None
    pagerank: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Pagerank"),
        pydantic.Field(
            alias="Pagerank",
            description="This field is long-deprecated in favour of Pagerank_NS, it is no longer maintained and can break at any moment.",
        ),
    ] = None
    """
    This field is long-deprecated in favour of Pagerank_NS, it is no longer maintained and can break at any moment.
    """

    pagerank_ns: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="PagerankNS"),
        pydantic.Field(
            alias="PagerankNS",
            description="Pagerank-NearestSeeds is a pagerank score for the doc, calculated using NearestSeeds method. This is the production PageRank value teams should use.",
        ),
    ] = None
    """
    Pagerank-NearestSeeds is a pagerank score for the doc, calculated using NearestSeeds method. This is the production PageRank value teams should use.
    """

    repid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Repid"),
        pydantic.Field(
            alias="Repid",
            description=" is the webmirror representative id of the canonical url. Urls with the same repid are considered as dups in webmirror. WARNING: use this field with caution! The webmirror duprules change frequently, so this value only reflects the duprules at the time when the canonical's docjoin is built.",
        ),
    ] = None
    """
     is the webmirror representative id of the canonical url. Urls with the same repid are considered as dups in webmirror. WARNING: use this field with caution! The webmirror duprules change frequently, so this value only reflects the duprules at the time when the canonical's docjoin is built.
    """

    science_metadata: typing_extensions.Annotated[
        typing.Optional[ScienceCitation],
        FieldMetadata(alias="ScienceMetadata"),
        pydantic.Field(alias="ScienceMetadata", description="Citation data for science articles."),
    ] = None
    """
    Citation data for science articles.
    """

    url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="URL"),
        pydantic.Field(
            alias="URL",
            description="WARNING: the URL does NOT uniquely identify a document ANYMORE. For a unique identifier across all documents in production please refer to the field 'id().key()' listed above. Reason: foo.bar:/http and foo.bar:/http:SMARTPHONE share the same URL, but the body of the two documents might differ because of different crawl-context (desktop vs. smartphone in this example).",
        ),
    ] = None
    """
    WARNING: the URL does NOT uniquely identify a document ANYMORE. For a unique identifier across all documents in production please refer to the field 'id().key()' listed above. Reason: foo.bar:/http and foo.bar:/http:SMARTPHONE share the same URL, but the body of the two documents might differ because of different crawl-context (desktop vs. smartphone in this example).
    """

    url_after_redirects: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="URLAfterRedirects"), pydantic.Field(alias="URLAfterRedirects")
    ] = None
    url_encoding: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="URLEncoding"),
        pydantic.Field(alias="URLEncoding", description="See webutil/urlencoding"),
    ] = None
    """
    See webutil/urlencoding
    """

    content: typing.Optional[GDocumentBaseContent] = None
    directory: typing.Optional[typing.List[GDocumentBaseDirectory]] = None
    ecn_fp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ecnFp"),
        pydantic.Field(
            alias="ecnFp",
            description="96-bit fingerprint of the canonical url's webmirror equivalence class name as of when this cdoc was exported.",
        ),
    ] = None
    """
    96-bit fingerprint of the canonical url's webmirror equivalence class name as of when this cdoc was exported.
    """

    id: typing.Optional[IndexingCrawlerIdServingDocumentIdentifier] = pydantic.Field(default=None)
    """
    The primary identifier of a production document is the document key given in the ServingDocumentIdentifier, which is the same as the row-key in Alexandria, and represents a URL and its crawling context. In your production code, please always assume that the document key is the only way to uniquely identify a document. ## Recommended way of reading: const string& doc_key = cdoc.doc().id().key(); ## CHECK(!doc_key.empty()); More background information can be found in google3/indexing/crawler_id/servingdocumentidentifier.proto The ServingDocumentIdentifier uniquely identifies a document in serving and also distinguishes between experimental vs. production documents. The SDI is also used as an input for the union/muppet key generation in serving.
    """

    localsearch_doc_info: typing_extensions.Annotated[
        typing.Optional[LocalsearchDocInfo],
        FieldMetadata(alias="localsearchDocInfo"),
        pydantic.Field(alias="localsearchDocInfo", description="Localsearch-specific data."),
    ] = None
    """
    Localsearch-specific data.
    """

    ocean_doc_info: typing_extensions.Annotated[
        typing.Optional[OceanDocInfo],
        FieldMetadata(alias="oceanDocInfo"),
        pydantic.Field(alias="oceanDocInfo", description="Ocean-specific data."),
    ] = None
    """
    Ocean-specific data.
    """

    originalcontent: typing.Optional[GDocumentBaseOriginalContent] = None
    user_agent_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="userAgentName"),
        pydantic.Field(
            alias="userAgentName",
            description="The user agent name used to crawl the URL. See //crawler/engine/webmirror_user_agents.h for the list of user-agents (e.g. crawler::WebmirrorUserAgents::kGoogleBot). NOTE: This field is copied from the first WEBMIRROR FetchReplyClientInfo in trawler_fetch_info column. We leave this field unpopulated if no WEBMIRROR FecthReplyClientInfo is found. As the submission of cl/51488336, Alexandria starts to populate this field. However, docjoins from freshdocs (or any other source), won't have this field populated, because we believe no one needs to read this field from freshdocs docjoins.",
        ),
    ] = None
    """
    The user agent name used to crawl the URL. See //crawler/engine/webmirror_user_agents.h for the list of user-agents (e.g. crawler::WebmirrorUserAgents::kGoogleBot). NOTE: This field is copied from the first WEBMIRROR FetchReplyClientInfo in trawler_fetch_info column. We leave this field unpopulated if no WEBMIRROR FecthReplyClientInfo is found. As the submission of cl/51488336, Alexandria starts to populate this field. However, docjoins from freshdocs (or any other source), won't have this field populated, because we believe no one needs to read this field from freshdocs docjoins.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
