

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .trawler_fetch_reply_data_protocol_response_content_type import TrawlerFetchReplyDataProtocolResponseContentType
from .trawler_fetch_reply_data_protocol_response_http_version import TrawlerFetchReplyDataProtocolResponseHttpVersion


class TrawlerFetchReplyDataProtocolResponse(UniversalBaseModel):
    """
    Group with protocol specific response (determined by the protocol of the url that generated the content we return).
    """

    code: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Code"),
        pydantic.Field(
            alias="Code",
            description="Response code. We emulate the HTTP response codes for all protocols that we know. -- HTTP: response code for the downloaded page. -- FTP: similar with HTTP: 200 - OK, 40X - errors (not found, etc), 500 - server unavailable",
        ),
    ] = None
    """
    Response code. We emulate the HTTP response codes for all protocols that we know. -- HTTP: response code for the downloaded page. -- FTP: similar with HTTP: 200 - OK, 40X - errors (not found, etc), 500 - server unavailable
    """

    content_type: typing_extensions.Annotated[
        typing.Optional[TrawlerFetchReplyDataProtocolResponseContentType],
        FieldMetadata(alias="ContentType"),
        pydantic.Field(
            alias="ContentType", description="Content type as inferred by the fetcher (webutil/http/content-type.proto)"
        ),
    ] = None
    """
    Content type as inferred by the fetcher (webutil/http/content-type.proto)
    """

    cutoff_size: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="CutoffSize"),
        pydantic.Field(
            alias="CutoffSize",
            description="Where did we cut off? Includes headers plus truncated but uncompressed content. Present if and only if we truncated the document.",
        ),
    ] = None
    """
    Where did we cut off? Includes headers plus truncated but uncompressed content. Present if and only if we truncated the document.
    """

    http_version: typing_extensions.Annotated[
        typing.Optional[TrawlerFetchReplyDataProtocolResponseHttpVersion],
        FieldMetadata(alias="HttpVersion"),
        pydantic.Field(
            alias="HttpVersion",
            description="DEPRECATED, see field 113. Stores the HTTP version we used in the final hop.",
        ),
    ] = None
    """
    DEPRECATED, see field 113. Stores the HTTP version we used in the final hop.
    """

    protocol_version_fallback: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="ProtocolVersionFallback"),
        pydantic.Field(
            alias="ProtocolVersionFallback",
            description="DEPRECATED, see field 114. Whether we fallback from HTTP/2 to HTTP/1.1 during fetch. The fallback could happen in any hops and there can be at most one fallback because once fallback happens, we will not try HTTP/2 anymore.",
        ),
    ] = None
    """
    DEPRECATED, see field 114. Whether we fallback from HTTP/2 to HTTP/1.1 during fetch. The fallback could happen in any hops and there can be at most one fallback because once fallback happens, we will not try HTTP/2 anymore.
    """

    un_truncated_size: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="UnTruncatedSize"),
        pydantic.Field(
            alias="UnTruncatedSize",
            description="The amount of data we got from the webserver before any truncation, but after undoing any HTTP gzip/deflate encoding. For HTTP, this includes headers and uncompressed content. Content size is excluded if content was not successfully fetched. See description above TotalFetchedSize for comparison.",
        ),
    ] = None
    """
    The amount of data we got from the webserver before any truncation, but after undoing any HTTP gzip/deflate encoding. For HTTP, this includes headers and uncompressed content. Content size is excluded if content was not successfully fetched. See description above TotalFetchedSize for comparison.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
