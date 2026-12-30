

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .htmlrender_webkit_headless_proto_web_kit_fetch_metadata import HtmlrenderWebkitHeadlessProtoWebKitFetchMetadata
from .indexing_embedded_content_fetch_url_response_metadata import IndexingEmbeddedContentFetchUrlResponseMetadata
from .trawler_fetch_reply_data import TrawlerFetchReplyData
from .trawler_fetch_status import TrawlerFetchStatus
from .wireless_transcoder_fetch_fetch_source_info import WirelessTranscoderFetchFetchSourceInfo


class IndexingEmbeddedContentLinkInfo(UniversalBaseModel):
    """
    Information about one embedded link. Next tag: 18
    """

    content_length: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="contentLength"),
        pydantic.Field(
            alias="contentLength",
            description="Size of the HTTP body (payload of the HTTP response, excluding headers), pre-decompression. Equal to the value of the Content-Length header if any. NOTE: if this proto is converted to from ReferencedResource, we have to use the size of the full HTTP response (i.e. http_response_length) as an approximation, as we could not get the size of HTTP headers.",
        ),
    ] = None
    """
    Size of the HTTP body (payload of the HTTP response, excluding headers), pre-decompression. Equal to the value of the Content-Length header if any. NOTE: if this proto is converted to from ReferencedResource, we have to use the size of the full HTTP response (i.e. http_response_length) as an approximation, as we could not get the size of HTTP headers.
    """

    content_type: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ] = None
    crawl_duration: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="crawlDuration"),
        pydantic.Field(
            alias="crawlDuration", description="Time spent downloading this resource, in milliseconds. Not a timestamp!"
        ),
    ] = None
    """
    Time spent downloading this resource, in milliseconds. Not a timestamp!
    """

    crawl_status: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="crawlStatus"),
        pydantic.Field(
            alias="crawlStatus",
            description="Enum values for crawl_status are defined in indexing/converter/proto/converter.proto",
        ),
    ] = None
    """
    Enum values for crawl_status are defined in indexing/converter/proto/converter.proto
    """

    crawl_timestamp: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="crawlTimestamp"), pydantic.Field(alias="crawlTimestamp")
    ] = None
    deprecated_redirect: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="deprecatedRedirect"),
        pydantic.Field(alias="deprecatedRedirect"),
    ] = None
    fetch_source_info: typing_extensions.Annotated[
        typing.Optional[typing.List[WirelessTranscoderFetchFetchSourceInfo]],
        FieldMetadata(alias="fetchSourceInfo"),
        pydantic.Field(alias="fetchSourceInfo", description="Where this resource comes from."),
    ] = None
    """
    Where this resource comes from.
    """

    fetch_status: typing_extensions.Annotated[
        typing.Optional[TrawlerFetchStatus],
        FieldMetadata(alias="fetchStatus"),
        pydantic.Field(alias="fetchStatus", description="Fetch status from trawler."),
    ] = None
    """
    Fetch status from trawler.
    """

    fetch_url_response_metadata: typing_extensions.Annotated[
        typing.Optional[IndexingEmbeddedContentFetchUrlResponseMetadata],
        FieldMetadata(alias="fetchUrlResponseMetadata"),
        pydantic.Field(alias="fetchUrlResponseMetadata", description="Populated from embedded-content fetch server."),
    ] = None
    """
    Populated from embedded-content fetch server.
    """

    frd: typing.Optional[TrawlerFetchReplyData] = pydantic.Field(default=None)
    """
    FetchReplyData from trawler.
    """

    http_response_length: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="httpResponseLength"),
        pydantic.Field(
            alias="httpResponseLength",
            description="Size of the full HTTP response (headers and body pre-decompression). Semantically equal to content_length plus size of the HTTP headers.",
        ),
    ] = None
    """
    Size of the full HTTP response (headers and body pre-decompression). Semantically equal to content_length plus size of the HTTP headers.
    """

    is_cacheable: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isCacheable"), pydantic.Field(alias="isCacheable")
    ] = None
    is_roboted_content_from_fastnet: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isRobotedContentFromFastnet"),
        pydantic.Field(alias="isRobotedContentFromFastnet"),
    ] = None
    uncompressed_content_length: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="uncompressedContentLength"),
        pydantic.Field(
            alias="uncompressedContentLength",
            description="Size of the HTTP body (payload of the HTTP response, excluding headers), post-decompression. Equal to content_length if the body was not compressed to begin with. NOTE: if this proto is converted to from ReferencedResource, we have to use the size of the full HTTP response as an approximation, as we could not get the size of HTTP headers.",
        ),
    ] = None
    """
    Size of the HTTP body (payload of the HTTP response, excluding headers), post-decompression. Equal to content_length if the body was not compressed to begin with. NOTE: if this proto is converted to from ReferencedResource, we have to use the size of the full HTTP response as an approximation, as we could not get the size of HTTP headers.
    """

    url: typing.Optional[str] = None
    webkit_fetch_metadata: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoWebKitFetchMetadata],
        FieldMetadata(alias="webkitFetchMetadata"),
        pydantic.Field(alias="webkitFetchMetadata"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
