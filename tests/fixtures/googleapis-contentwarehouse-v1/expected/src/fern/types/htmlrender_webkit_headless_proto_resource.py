

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .htmlrender_webkit_headless_proto_resource_http_header import HtmlrenderWebkitHeadlessProtoResourceHttpHeader
from .wireless_transcoder_fetch_fetch_metadata import WirelessTranscoderFetchFetchMetadata
from .wireless_transcoder_fetch_fetch_source_info import WirelessTranscoderFetchFetchSourceInfo


class HtmlrenderWebkitHeadlessProtoResource(UniversalBaseModel):
    """
    Next id: 9.
    """

    content: typing.Optional[str] = pydantic.Field(default=None)
    """
    content contains a complete HTTP response message including the HTTP status line, headers and body. For example: HTTP/1.1 200 OK\\r\\n Content-Type: text/html\\r\\n \\r\\n ... content ... For inputs (RenderRequest.resource): Any HTTP content encoding (e.g. gzip) and transfer encoding (e.g. chunked) MUST be decoded. HTTP content and transfer encoding headers will be ignored if present. For outputs (RenderResponse.referenced_resource_content): The body will be decoded (no content or transfer encoding) however any content or transfer encoding headers present in the original fetch response will be passed through. Decoding this field requires a correct text encoding. The charset field of Document proto can be a good guess but is not guaranteed to be correct.
    """

    fetch_source_info: typing_extensions.Annotated[
        typing.Optional[typing.List[WirelessTranscoderFetchFetchSourceInfo]],
        FieldMetadata(alias="fetchSourceInfo"),
        pydantic.Field(alias="fetchSourceInfo", description="Where this resource comes from."),
    ] = None
    """
    Where this resource comes from.
    """

    final_content_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="finalContentUrl"),
        pydantic.Field(
            alias="finalContentUrl",
            description="The url that contributes the final content. Only existed when metadata contains FetchReplyData.",
        ),
    ] = None
    """
    The url that contributes the final content. Only existed when metadata contains FetchReplyData.
    """

    metadata: typing.Optional[typing.List[WirelessTranscoderFetchFetchMetadata]] = None
    method: typing.Optional[int] = pydantic.Field(default=None)
    """
    The HTTP request method (GET, HEAD, POST, etc) used for this request. Values are taken from the HTTPHeaders::Protocol enum in webutil/http/httputils.h. If it's not set, we will infer GET or POST based on the presence of post_data.
    """

    post_data: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="postData"), pydantic.Field(alias="postData")
    ] = None
    request_header: typing_extensions.Annotated[
        typing.Optional[typing.List[HtmlrenderWebkitHeadlessProtoResourceHttpHeader]],
        FieldMetadata(alias="requestHeader"),
        pydantic.Field(
            alias="requestHeader",
            description="Only necessary headers are included in the resource key by default. See google3/htmlrender/webkit_headless/resource_key.cc",
        ),
    ] = None
    """
    Only necessary headers are included in the resource key by default. See google3/htmlrender/webkit_headless/resource_key.cc
    """

    url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
