

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .htmlrender_webkit_headless_proto_box import HtmlrenderWebkitHeadlessProtoBox
from .htmlrender_webkit_headless_proto_redirect_hop import HtmlrenderWebkitHeadlessProtoRedirectHop
from .htmlrender_webkit_headless_proto_referenced_resource import HtmlrenderWebkitHeadlessProtoReferencedResource
from .htmlrender_webkit_headless_proto_render_event import HtmlrenderWebkitHeadlessProtoRenderEvent
from .htmlrender_webkit_headless_proto_render_tree_node import HtmlrenderWebkitHeadlessProtoRenderTreeNode
from .htmlrender_webkit_headless_proto_style import HtmlrenderWebkitHeadlessProtoStyle


class HtmlrenderWebkitHeadlessProtoDocument(UniversalBaseModel):
    """
    Next available tag: 24
    """

    base_uri: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="baseUri"),
        pydantic.Field(alias="baseUri", description="Document's base uri."),
    ] = None
    """
    Document's base uri.
    """

    charset: typing.Optional[str] = pydantic.Field(default=None)
    """
    Document's charset.
    """

    content_height: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="contentHeight"), pydantic.Field(alias="contentHeight")
    ] = None
    content_language: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contentLanguage"),
        pydantic.Field(alias="contentLanguage", description="Document's language."),
    ] = None
    """
    Document's language.
    """

    content_width: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="contentWidth"),
        pydantic.Field(
            alias="contentWidth",
            description="These fields contain the actual width and height of the document content, which may exceed the size of the rendering viewport. *DEPRECATED* Use rendered_content_area instead. These two fields always assume the content area begins at viewport coordinates (0,0).",
        ),
    ] = None
    """
    These fields contain the actual width and height of the document content, which may exceed the size of the rendering viewport. *DEPRECATED* Use rendered_content_area instead. These two fields always assume the content area begins at viewport coordinates (0,0).
    """

    dom_tree_node: typing_extensions.Annotated[
        typing.Optional[typing.List["HtmlrenderWebkitHeadlessProtoDomTreeNode"]],
        FieldMetadata(alias="domTreeNode"),
        pydantic.Field(
            alias="domTreeNode",
            description="A flat list of all the DOMTreeNodes in the DOM. A flat list is preferred to a tree to avoid recursion and potential stack overflows. Note that the first node in this list will always be the root node.",
        ),
    ] = None
    """
    A flat list of all the DOMTreeNodes in the DOM. A flat list is preferred to a tree to avoid recursion and potential stack overflows. Note that the first node in this list will always be the root node.
    """

    frame_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="frameId"),
        pydantic.Field(
            alias="frameId",
            description="A unique identifier for the frame (browser window of iframe) this document is loaded in. This identifier matches the identifiers used in the timeline data to identify frames and therefore only set if the record_timeline field of the RenderRequest message was set to true. frame_id is not supported on Chromium.",
        ),
    ] = None
    """
    A unique identifier for the frame (browser window of iframe) this document is loaded in. This identifier matches the identifiers used in the timeline data to identify frames and therefore only set if the record_timeline field of the RenderRequest message was set to true. frame_id is not supported on Chromium.
    """

    frame_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="frameName"),
        pydantic.Field(
            alias="frameName",
            description="The name of the frame (browser window of iframe) this document is loaded in. May not be set if the frame name was empty.",
        ),
    ] = None
    """
    The name of the frame (browser window of iframe) this document is loaded in. May not be set if the frame name was empty.
    """

    javascript_time_of_day: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="javascriptTimeOfDay"),
        pydantic.Field(
            alias="javascriptTimeOfDay",
            description="-------------------------------------------------------------------------- Input context. These fields are copied from RenderRequest so that Document can be a self contained protobuf. We would've liked to place them in a ## nested InputContext message but it's too late now. ## Time specified to RenderRequest.JavaScriptOptions.time_of_day, if any. ## End of input context. Output-only fields below.",
        ),
    ] = None
    """
    -------------------------------------------------------------------------- Input context. These fields are copied from RenderRequest so that Document can be a self contained protobuf. We would've liked to place them in a ## nested InputContext message but it's too late now. ## Time specified to RenderRequest.JavaScriptOptions.time_of_day, if any. ## End of input context. Output-only fields below.
    """

    redirect_hop: typing_extensions.Annotated[
        typing.Optional[typing.List[HtmlrenderWebkitHeadlessProtoRedirectHop]],
        FieldMetadata(alias="redirectHop"),
        pydantic.Field(
            alias="redirectHop",
            description="The chain of redirects (and redirect methods) used to get to the final resource for this Document. Deprecated: Use the redirect events in the render_event field instead.",
        ),
    ] = None
    """
    The chain of redirects (and redirect methods) used to get to the final resource for this Document. Deprecated: Use the redirect events in the render_event field instead.
    """

    referenced_resource: typing_extensions.Annotated[
        typing.Optional[typing.List[HtmlrenderWebkitHeadlessProtoReferencedResource]],
        FieldMetadata(alias="referencedResource"),
        pydantic.Field(
            alias="referencedResource",
            description="Contains a list of Resources which the renderer requested -- both those that were found and those that were not. Resources are returned in the order that they were requested.",
        ),
    ] = None
    """
    Contains a list of Resources which the renderer requested -- both those that were found and those that were not. Resources are returned in the order that they were requested.
    """

    render_event: typing_extensions.Annotated[
        typing.Optional[typing.List[HtmlrenderWebkitHeadlessProtoRenderEvent]],
        FieldMetadata(alias="renderEvent"),
        pydantic.Field(
            alias="renderEvent",
            description="Different types of events which happened during rendering. All events for this document's frame are included, so for example if a confirmation dialog is created before a client redirect to this document the ConfirmationDialogEvent will still be included even though the dialog was created by a different document. See render_event.proto for the types of events which are recorded. Note that this is present regardless of whether record_timeline was set in the RenderRequest.",
        ),
    ] = None
    """
    Different types of events which happened during rendering. All events for this document's frame are included, so for example if a confirmation dialog is created before a client redirect to this document the ConfirmationDialogEvent will still be included even though the dialog was created by a different document. See render_event.proto for the types of events which are recorded. Note that this is present regardless of whether record_timeline was set in the RenderRequest.
    """

    render_style: typing_extensions.Annotated[
        typing.Optional[typing.List[HtmlrenderWebkitHeadlessProtoStyle]],
        FieldMetadata(alias="renderStyle"),
        pydantic.Field(
            alias="renderStyle",
            description="See htmlrender_webkit_headless_utils::SerializeRenderStyle() if a serialized css string is wanted.",
        ),
    ] = None
    """
    See htmlrender_webkit_headless_utils::SerializeRenderStyle() if a serialized css string is wanted.
    """

    render_tree_node: typing_extensions.Annotated[
        typing.Optional[typing.List[HtmlrenderWebkitHeadlessProtoRenderTreeNode]],
        FieldMetadata(alias="renderTreeNode"),
        pydantic.Field(
            alias="renderTreeNode",
            description="A flat list of all the RenderTreeNodes from the render tree. A flat list is preferred to a tree to avoid recursion and potential stack overflows. Note that the first node in this list will always be the RenderTreeNode for the #document node (aka root).",
        ),
    ] = None
    """
    A flat list of all the RenderTreeNodes from the render tree. A flat list is preferred to a tree to avoid recursion and potential stack overflows. Note that the first node in this list will always be the RenderTreeNode for the #document node (aka root).
    """

    render_tree_quality_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="renderTreeQualityScore"),
        pydantic.Field(
            alias="renderTreeQualityScore",
            description="DEPRECATED - This field to be removed mid-2011. If you need this, use the library directly: //google3/htmlrender/webkit_headless/snapshot_quality Indicates how good or bad the rendering is from the perspective of the render tree. This is different from snapshot_quality_score in that the quality analysis examines everything that can be rendered, not just the portion within the document's viewport. It also ignores missing resouces with fixed width/height specified in the tag. A score of 1 (100%) implies the entire document can be rendered at the best quality and a score of 0 implies the entire document is unusable.",
        ),
    ] = None
    """
    DEPRECATED - This field to be removed mid-2011. If you need this, use the library directly: //google3/htmlrender/webkit_headless/snapshot_quality Indicates how good or bad the rendering is from the perspective of the render tree. This is different from snapshot_quality_score in that the quality analysis examines everything that can be rendered, not just the portion within the document's viewport. It also ignores missing resouces with fixed width/height specified in the tag. A score of 1 (100%) implies the entire document can be rendered at the best quality and a score of 0 implies the entire document is unusable.
    """

    rendered_content_area: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoBox],
        FieldMetadata(alias="renderedContentArea"),
        pydantic.Field(
            alias="renderedContentArea",
            description="The bounding box which represents the whole area of rendered content, which may exceed the size of the rendering viewport. It doesn't include the body's margin.",
        ),
    ] = None
    """
    The bounding box which represents the whole area of rendered content, which may exceed the size of the rendering viewport. It doesn't include the body's margin.
    """

    scroll_x: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="scrollX"),
        pydantic.Field(
            alias="scrollX",
            description="Scroll offset of this document within the frame. Note that if expand_frame_to_content_height or expand_frame_to_content_width is true, this field reflects the final scroll offset after frame expansion.",
        ),
    ] = None
    """
    Scroll offset of this document within the frame. Note that if expand_frame_to_content_height or expand_frame_to_content_width is true, this field reflects the final scroll offset after frame expansion.
    """

    scroll_y: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="scrollY"), pydantic.Field(alias="scrollY")
    ] = None
    snapshot_quality_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="snapshotQualityScore"),
        pydantic.Field(
            alias="snapshotQualityScore",
            description="DEPRECATED - This field to be removed mid-2011. If you need this, use the library directly: //google3/htmlrender/webkit_headless/snapshot_quality Indicates how good or bad the rendered snapshot is within the rendered content area within the document's viewport. A score of 1 (100%) implies the snapshot is of best quality and a score of 0 implies the snapshot is unusable.",
        ),
    ] = None
    """
    DEPRECATED - This field to be removed mid-2011. If you need this, use the library directly: //google3/htmlrender/webkit_headless/snapshot_quality Indicates how good or bad the rendered snapshot is within the rendered content area within the document's viewport. A score of 1 (100%) implies the snapshot is of best quality and a score of 0 implies the snapshot is unusable.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Document's title.
    """

    uri: typing.Optional[str] = pydantic.Field(default=None)
    """
    Document uri is the URL that this document was fetched from. The displayed URL and base URL may be different. If this document was not fetched from any URL (e.g. iframe with no src, populated by script) uri will be "about:blank".
    """

    viewport: typing.Optional[HtmlrenderWebkitHeadlessProtoBox] = pydantic.Field(default=None)
    """
    The page's layout size.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .htmlrender_webkit_headless_proto_dom_tree_node import HtmlrenderWebkitHeadlessProtoDomTreeNode

update_forward_refs(
    HtmlrenderWebkitHeadlessProtoDocument,
    HtmlrenderWebkitHeadlessProtoDomTreeNode=HtmlrenderWebkitHeadlessProtoDomTreeNode,
)
