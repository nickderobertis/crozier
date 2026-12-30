

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .htmlrender_webkit_headless_proto_box import HtmlrenderWebkitHeadlessProtoBox
from .htmlrender_webkit_headless_proto_render_tree_node_inline_text_box import (
    HtmlrenderWebkitHeadlessProtoRenderTreeNodeInlineTextBox,
)


class HtmlrenderWebkitHeadlessProtoRenderTreeNode(UniversalBaseModel):
    box: typing.Optional[HtmlrenderWebkitHeadlessProtoBox] = pydantic.Field(default=None)
    """
    Box is set for render blocks ( , , etc). Box for any RenderTreeNode can be found either in the RenderTreeNode itself or by traversing up the ancestors until a RenderTreeNode with a Box is found.
    """

    child_render_tree_node_index: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="childRenderTreeNodeIndex"),
        pydantic.Field(
            alias="childRenderTreeNodeIndex",
            description="child_render_tree_node_index is an index into the list of RenderTreeNodes stored in the Document. *** WARNING ***: Don't use this field. Applications should not rely on the structure of the render tree. This is an internal browser implementation detail and it changes from time to time. Generally, applications should obtain rendering information by starting with the relevant DOMTreeNode and following pointers from there to the relevant RenderTreeNodes.",
        ),
    ] = None
    """
    child_render_tree_node_index is an index into the list of RenderTreeNodes stored in the Document. *** WARNING ***: Don't use this field. Applications should not rely on the structure of the render tree. This is an internal browser implementation detail and it changes from time to time. Generally, applications should obtain rendering information by starting with the relevant DOMTreeNode and following pointers from there to the relevant RenderTreeNodes.
    """

    dom_tree_node_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="domTreeNodeIndex"),
        pydantic.Field(
            alias="domTreeNodeIndex",
            description="Index of the DOMTreeNode for which this RenderTreeNode is applicable. This index can be used to lookup a DOMTreeNode from list of DOMTreeNodes stored in the Document.",
        ),
    ] = None
    """
    Index of the DOMTreeNode for which this RenderTreeNode is applicable. This index can be used to lookup a DOMTreeNode from list of DOMTreeNodes stored in the Document.
    """

    inline_text_box: typing_extensions.Annotated[
        typing.Optional[typing.List[HtmlrenderWebkitHeadlessProtoRenderTreeNodeInlineTextBox]],
        FieldMetadata(alias="inlineTextBox"),
        pydantic.Field(alias="inlineTextBox"),
    ] = None
    rendered_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="renderedText"),
        pydantic.Field(
            alias="renderedText",
            description="The actual text that was rendered. This is applicable only for text nodes.",
        ),
    ] = None
    """
    The actual text that was rendered. This is applicable only for text nodes.
    """

    style_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="styleIndex"),
        pydantic.Field(
            alias="styleIndex",
            description="Style index is set for rendered nodes (text nodes, image nodes, widgets, etc). The style_index can be used to lookup the style from the list of styles stored in the Document.",
        ),
    ] = None
    """
    Style index is set for rendered nodes (text nodes, image nodes, widgets, etc). The style_index can be used to lookup the style from the list of styles stored in the Document.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
