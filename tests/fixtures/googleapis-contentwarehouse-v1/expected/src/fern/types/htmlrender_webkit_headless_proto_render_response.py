

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .htmlrender_webkit_headless_proto_chromium_trace import HtmlrenderWebkitHeadlessProtoChromiumTrace
from .htmlrender_webkit_headless_proto_cookie import HtmlrenderWebkitHeadlessProtoCookie
from .htmlrender_webkit_headless_proto_dom_storage_item import HtmlrenderWebkitHeadlessProtoDomStorageItem
from .htmlrender_webkit_headless_proto_image import HtmlrenderWebkitHeadlessProtoImage
from .htmlrender_webkit_headless_proto_partial_render import HtmlrenderWebkitHeadlessProtoPartialRender
from .htmlrender_webkit_headless_proto_pdf import HtmlrenderWebkitHeadlessProtoPdf
from .htmlrender_webkit_headless_proto_render_extension_result import HtmlrenderWebkitHeadlessProtoRenderExtensionResult
from .htmlrender_webkit_headless_proto_render_stats import HtmlrenderWebkitHeadlessProtoRenderStats
from .htmlrender_webkit_headless_proto_resource import HtmlrenderWebkitHeadlessProtoResource


class HtmlrenderWebkitHeadlessProtoRenderResponse(UniversalBaseModel):
    """
    See go/wrs-render-quality for how to evaluate the results. Next id: 24
    """

    chromium_trace: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoChromiumTrace],
        FieldMetadata(alias="chromiumTrace"),
        pydantic.Field(
            alias="chromiumTrace",
            description="Contains chromium trace generated during page rendering. This is present if a chromium_trace_config was provided in the request.",
        ),
    ] = None
    """
    Contains chromium trace generated during page rendering. This is present if a chromium_trace_config was provided in the request.
    """

    cookie: typing.Optional[typing.List[HtmlrenderWebkitHeadlessProtoCookie]] = pydantic.Field(default=None)
    """
    Contents of the browser's cookie jar. (if cookies_enabled was set to true in the RenderRequest).
    """

    document: typing.Optional["HtmlrenderWebkitHeadlessProtoDocument"] = pydantic.Field(default=None)
    """
    Contains the DOM tree, render tree and more. For details consult document.proto.
    """

    exception_detail: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="exceptionDetail"),
        pydantic.Field(
            alias="exceptionDetail", description="Provides extra debugging details when certain exception bits are set."
        ),
    ] = None
    """
    Provides extra debugging details when certain exception bits are set.
    """

    exceptions: typing.Optional[str] = pydantic.Field(default=None)
    """
    Exceptions (possibly serious conditions) that occurred during this rendering. 0 means none. Bitfield encoding. See the RenderingException enum above for an explanation.
    """

    extension_result: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoRenderExtensionResult],
        FieldMetadata(alias="extensionResult"),
        pydantic.Field(
            alias="extensionResult",
            description="Render extension results (if `devtools_script` was provided with the request.)",
        ),
    ] = None
    """
    Render extension results (if `devtools_script` was provided with the request.)
    """

    final_client_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="finalClientUrl"),
        pydantic.Field(
            alias="finalClientUrl",
            description="This field contains the final url as would appear in the web browser's address bar. Note that JavaScript can modify the contents of the location bar so this URL may not appear on the list of referenced resources. If we fail to follow a redirect this field will contain the URL that we failed to redirect to, not the last one we successfully loaded.",
        ),
    ] = None
    """
    This field contains the final url as would appear in the web browser's address bar. Note that JavaScript can modify the contents of the location bar so this URL may not appear on the list of referenced resources. If we fail to follow a redirect this field will contain the URL that we failed to redirect to, not the last one we successfully loaded.
    """

    image: typing.Optional[typing.List[HtmlrenderWebkitHeadlessProtoImage]] = pydantic.Field(default=None)
    """
    Contains the viewport images rendered by webkit (if generate_image was set to true in the RenderRequest). Will also contain the print-mode images (if generate_print_mode_images was set to true).
    """

    local_storage: typing_extensions.Annotated[
        typing.Optional[typing.List[HtmlrenderWebkitHeadlessProtoDomStorageItem]],
        FieldMetadata(alias="localStorage"),
        pydantic.Field(alias="localStorage", description="Contents of the browser's local storage."),
    ] = None
    """
    Contents of the browser's local storage.
    """

    partial_render: typing_extensions.Annotated[
        typing.Optional[typing.List[HtmlrenderWebkitHeadlessProtoPartialRender]],
        FieldMetadata(alias="partialRender"),
        pydantic.Field(
            alias="partialRender", description="Partial render snapshots (if requested by a render extension)"
        ),
    ] = None
    """
    Partial render snapshots (if requested by a render extension)
    """

    pdf: typing.Optional[HtmlrenderWebkitHeadlessProtoPdf] = pydantic.Field(default=None)
    """
    Contains the PDF document (if generate_pdf was set to true in the RenderRequest)
    """

    referenced_resource_content: typing_extensions.Annotated[
        typing.Optional[typing.List[HtmlrenderWebkitHeadlessProtoResource]],
        FieldMetadata(alias="referencedResourceContent"),
        pydantic.Field(
            alias="referencedResourceContent",
            description="Contents for all the urls fetched by the render server. This field is present only if generate_referenced_resource_content was set to true in the RenderRequest.",
        ),
    ] = None
    """
    Contents for all the urls fetched by the render server. This field is present only if generate_referenced_resource_content was set to true in the RenderRequest.
    """

    render_stats: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoRenderStats],
        FieldMetadata(alias="renderStats"),
        pydantic.Field(
            alias="renderStats",
            description="Time to render the url, total size of a document, number of referenced images, etc will be part of RenderStats.",
        ),
    ] = None
    """
    Time to render the url, total size of a document, number of referenced images, etc will be part of RenderStats.
    """

    session_storage: typing_extensions.Annotated[
        typing.Optional[typing.List[HtmlrenderWebkitHeadlessProtoDomStorageItem]],
        FieldMetadata(alias="sessionStorage"),
        pydantic.Field(alias="sessionStorage", description="Contents of the browser's session storage."),
    ] = None
    """
    Contents of the browser's session storage.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Contains the page title produced by webkit, in the UTF-8 encoding.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .htmlrender_webkit_headless_proto_document import HtmlrenderWebkitHeadlessProtoDocument
from .htmlrender_webkit_headless_proto_dom_tree_node import HtmlrenderWebkitHeadlessProtoDomTreeNode

update_forward_refs(
    HtmlrenderWebkitHeadlessProtoRenderResponse,
    HtmlrenderWebkitHeadlessProtoDocument=HtmlrenderWebkitHeadlessProtoDocument,
    HtmlrenderWebkitHeadlessProtoDomTreeNode=HtmlrenderWebkitHeadlessProtoDomTreeNode,
)
