

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .htmlrender_webkit_headless_proto_referenced_resource_fetch_status import (
    HtmlrenderWebkitHeadlessProtoReferencedResourceFetchStatus,
)
from .htmlrender_webkit_headless_proto_referenced_resource_fetch_timing import (
    HtmlrenderWebkitHeadlessProtoReferencedResourceFetchTiming,
)
from .htmlrender_webkit_headless_proto_referenced_resource_http_header import (
    HtmlrenderWebkitHeadlessProtoReferencedResourceHttpHeader,
)
from .htmlrender_webkit_headless_proto_web_kit_fetch_metadata import HtmlrenderWebkitHeadlessProtoWebKitFetchMetadata
from .wireless_transcoder_fetch_fetch_metadata import WirelessTranscoderFetchFetchMetadata
from .wireless_transcoder_fetch_fetch_source_info import WirelessTranscoderFetchFetchSourceInfo


class HtmlrenderWebkitHeadlessProtoReferencedResource(UniversalBaseModel):
    """
    ReferencedResource contains an entry per url referenced by the browser while rendering a document. Next tag available: 20
    """

    canceled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    True if this fetch was canceled due to render server policy. e.g. the page exceeded the fetch budget or an extension canceled the fetch.
    """

    content_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="contentType"),
        pydantic.Field(
            alias="contentType",
            description="Content type of this resource (webutil/http/content-type.h). The content type is from guess based on the file extension, any mime type in http headers at the beginning of the content, any content-disposition http header, and the content body itself. Note: the content type defined in webutil/http/content-type.proto is incomplete. If you are interested in missing types, please update the enum and the logic of content type detection.",
        ),
    ] = None
    """
    Content type of this resource (webutil/http/content-type.h). The content type is from guess based on the file extension, any mime type in http headers at the beginning of the content, any content-disposition http header, and the content body itself. Note: the content type defined in webutil/http/content-type.proto is incomplete. If you are interested in missing types, please update the enum and the logic of content type detection.
    """

    dom_tree_node_index: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="domTreeNodeIndex"),
        pydantic.Field(
            alias="domTreeNodeIndex",
            description="DOMTreeNode index which has the url as one of its attributes specified using either src, href or background attributes. src attribute applies to img, script, frame and iframe nodes, href applies to link nodes and background applies to body node. It is possible for a url to be referenced by multiple DOM nodes. For e.g. an tag with the same src attribute can occur in multiple places within a document. It is possible for a url to not have any DOM node reference. For example, redirects don't have DOM tree nodes.",
        ),
    ] = None
    """
    DOMTreeNode index which has the url as one of its attributes specified using either src, href or background attributes. src attribute applies to img, script, frame and iframe nodes, href applies to link nodes and background applies to body node. It is possible for a url to be referenced by multiple DOM nodes. For e.g. an tag with the same src attribute can occur in multiple places within a document. It is possible for a url to not have any DOM node reference. For example, redirects don't have DOM tree nodes.
    """

    failed_http_access_control_check: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="failedHttpAccessControlCheck"),
        pydantic.Field(
            alias="failedHttpAccessControlCheck",
            description="True when a HTTP request succeeded but the resource was not made accessible to script due to a HTTP Access Control (CORS) failure. This field is not implemented on Chromium.",
        ),
    ] = None
    """
    True when a HTTP request succeeded but the resource was not made accessible to script due to a HTTP Access Control (CORS) failure. This field is not implemented on Chromium.
    """

    fetch_source_info: typing_extensions.Annotated[
        typing.Optional[typing.List[WirelessTranscoderFetchFetchSourceInfo]],
        FieldMetadata(alias="fetchSourceInfo"),
        pydantic.Field(alias="fetchSourceInfo", description="Where this resource comes from."),
    ] = None
    """
    Where this resource comes from.
    """

    fetch_status: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoReferencedResourceFetchStatus],
        FieldMetadata(alias="fetchStatus"),
        pydantic.Field(
            alias="fetchStatus",
            description="The FetchStatus returned by the fetcher. Values are taken from wireless_transcoder_fetch.FetchConstants.FetchStatus in fetch_service.proto. The default value is SUCCESS(0).",
        ),
    ] = None
    """
    The FetchStatus returned by the fetcher. Values are taken from wireless_transcoder_fetch.FetchConstants.FetchStatus in fetch_service.proto. The default value is SUCCESS(0).
    """

    http_header: typing_extensions.Annotated[
        typing.Optional[typing.List[HtmlrenderWebkitHeadlessProtoReferencedResourceHttpHeader]],
        FieldMetadata(alias="httpHeader"),
        pydantic.Field(alias="httpHeader", description="HTTP headers from the fetcher."),
    ] = None
    """
    HTTP headers from the fetcher.
    """

    http_response_code: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="httpResponseCode"),
        pydantic.Field(
            alias="httpResponseCode",
            description="HTTP response code if we had tried to fetch the url. Absence of this field indicates either we have not tried to fetch the url or the fetcher never got back to us with any response.",
        ),
    ] = None
    """
    HTTP response code if we had tried to fetch the url. Absence of this field indicates either we have not tried to fetch the url or the fetcher never got back to us with any response.
    """

    metadata: typing.Optional[typing.List[WirelessTranscoderFetchFetchMetadata]] = None
    post_data: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="postData"),
        pydantic.Field(
            alias="postData", description="The post_data field is only valid when the HTTP request method is POST."
        ),
    ] = None
    """
    The post_data field is only valid when the HTTP request method is POST.
    """

    redirect_target: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="redirectTarget"),
        pydantic.Field(
            alias="redirectTarget",
            description="If the http_response_code is a HTTP redirect, the redirect target will be stored here.",
        ),
    ] = None
    """
    If the http_response_code is a HTTP redirect, the redirect target will be stored here.
    """

    referenced_resource_content_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="referencedResourceContentIndex"),
        pydantic.Field(
            alias="referencedResourceContentIndex",
            description="Indicates which referenced_resource_content (in RenderResponse) this RefencedResource points to. This field will be set only when there is referenced_resource_content for this RefencedResource in RenderResponse.",
        ),
    ] = None
    """
    Indicates which referenced_resource_content (in RenderResponse) this RefencedResource points to. This field will be set only when there is referenced_resource_content for this RefencedResource in RenderResponse.
    """

    request_header: typing_extensions.Annotated[
        typing.Optional[typing.List[HtmlrenderWebkitHeadlessProtoReferencedResourceHttpHeader]],
        FieldMetadata(alias="requestHeader"),
        pydantic.Field(
            alias="requestHeader",
            description="Only necessary headers are recorded. See google3/htmlrender/webkit_headless/resource_key.cc",
        ),
    ] = None
    """
    Only necessary headers are recorded. See google3/htmlrender/webkit_headless/resource_key.cc
    """

    request_method: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="requestMethod"),
        pydantic.Field(
            alias="requestMethod",
            description="The HTTP request method (GET, HEAD, POST, etc) used for this request. Values are taken from the HTTPHeaders::Protocol enum in webutil/http/httputils.h. HTTPHeaders::PROTO_GET",
        ),
    ] = None
    """
    The HTTP request method (GET, HEAD, POST, etc) used for this request. Values are taken from the HTTPHeaders::Protocol enum in webutil/http/httputils.h. HTTPHeaders::PROTO_GET
    """

    style_index: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="styleIndex"),
        pydantic.Field(
            alias="styleIndex",
            description="style index which has the url specified using either the background-image property or the list-style-image property.",
        ),
    ] = None
    """
    style index which has the url specified using either the background-image property or the list-style-image property.
    """

    synchronously_fetched: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="synchronouslyFetched"),
        pydantic.Field(alias="synchronouslyFetched", description="Whether it is synchronously fetched."),
    ] = None
    """
    Whether it is synchronously fetched.
    """

    timing: typing.Optional[typing.List[HtmlrenderWebkitHeadlessProtoReferencedResourceFetchTiming]] = None
    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Does not have a #fragment.
    """

    webkit_metadata: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoWebKitFetchMetadata],
        FieldMetadata(alias="webkitMetadata"),
        pydantic.Field(
            alias="webkitMetadata", description="Additional information webkit about this resource. e.g. intended usage"
        ),
    ] = None
    """
    Additional information webkit about this resource. e.g. intended usage
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
