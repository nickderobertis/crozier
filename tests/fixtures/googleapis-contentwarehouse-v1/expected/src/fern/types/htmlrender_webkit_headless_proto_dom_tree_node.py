

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .htmlrender_webkit_headless_proto_dom_tree_node_attribute import HtmlrenderWebkitHeadlessProtoDomTreeNodeAttribute
from .htmlrender_webkit_headless_proto_dom_tree_node_type import HtmlrenderWebkitHeadlessProtoDomTreeNodeType


class HtmlrenderWebkitHeadlessProtoDomTreeNode(UniversalBaseModel):
    """
    DOMTreeNode Defines a DOM Node. An instance can contain references to one or more children (of type DOMTreeNode) and one or more attributes. The DOMTreeNode also encapsulates rendering information (if applicable) in the form of references to one or more RenderTreeNodes. Next tag available: 16
    """

    attribute: typing.Optional[typing.List[HtmlrenderWebkitHeadlessProtoDomTreeNodeAttribute]] = None
    child_dom_tree_node_index: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="childDomTreeNodeIndex"),
        pydantic.Field(
            alias="childDomTreeNodeIndex",
            description="An index per child. Indexes can be used to fetch the DOMTreeNodes from the list maintained by the Document.",
        ),
    ] = None
    """
    An index per child. Indexes can be used to fetch the DOMTreeNodes from the list maintained by the Document.
    """

    current_source_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="currentSourceUrl"),
        pydantic.Field(
            alias="currentSourceUrl",
            description="For elements, the actual url that was used to fetch the image. Note that this field is set only if it is different from the 'src' attribute value.",
        ),
    ] = None
    """
    For elements, the actual url that was used to fetch the image. Note that this field is set only if it is different from the 'src' attribute value.
    """

    document: typing.Optional["HtmlrenderWebkitHeadlessProtoDocument"] = pydantic.Field(default=None)
    """
    If the node represents an iframe or a frame then document will be set.
    """

    html_tag_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="htmlTagType"),
        pydantic.Field(
            alias="htmlTagType",
            description="Identifies the HTML tag type (IMG, P, DIV, etc). Applicable only for DOM nodes that are representative of html elements. For a list of possible types refer HtmlTagEnum defined in webutil/html/htmltagenum.h.",
        ),
    ] = None
    """
    Identifies the HTML tag type (IMG, P, DIV, etc). Applicable only for DOM nodes that are representative of html elements. For a list of possible types refer HtmlTagEnum defined in webutil/html/htmltagenum.h.
    """

    is_clickable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isClickable"),
        pydantic.Field(
            alias="isClickable",
            description="Whether this DOM node responds to mouse clicks. This includes e.g. nodes that have had click event listeners attached via JavaScript as well as e.g. anchor tags that naturally navigate when clicked.",
        ),
    ] = None
    """
    Whether this DOM node responds to mouse clicks. This includes e.g. nodes that have had click event listeners attached via JavaScript as well as e.g. anchor tags that naturally navigate when clicked.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the node (document, text, comment, div, etc).
    """

    origin_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="originUrl"),
        pydantic.Field(
            alias="originUrl", description="URL of the script, if any, which created or populated this node."
        ),
    ] = None
    """
    URL of the script, if any, which created or populated this node.
    """

    referenced_resource_index: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="referencedResourceIndex"),
        pydantic.Field(
            alias="referencedResourceIndex",
            description="List of referenced resource indexes for any resources that this DOM tree node references.",
        ),
    ] = None
    """
    List of referenced resource indexes for any resources that this DOM tree node references.
    """

    render_tree_node_index: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="renderTreeNodeIndex"),
        pydantic.Field(
            alias="renderTreeNodeIndex",
            description="RenderTreeNode can be looked up from the list of RenderTreeNodes stored in the Document using render_tree_node_index. RenderTreeNode gives rendering information (bounding box, style that was applied, etc). Note: 1. If a DOMTreeNode does not have a RenderTreeNode then it is safe to assume that the DOMTreeNode has no effect on the rendering. DOMTreeNodes for a , ",
        ),
    ] = None
    """
    RenderTreeNode can be looked up from the list of RenderTreeNodes stored in the Document using render_tree_node_index. RenderTreeNode gives rendering information (bounding box, style that was applied, etc). Note: 1. If a DOMTreeNode does not have a RenderTreeNode then it is safe to assume that the DOMTreeNode has no effect on the rendering. DOMTreeNodes for a , 
    """

    type: typing.Optional[HtmlrenderWebkitHeadlessProtoDomTreeNodeType] = None
    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    The node value is applicable for TEXT_NODEs, DOCUMENT_TYPE_NODEs, COMMENT_NODEs, and user input elements such as , and <option>. For DOCUMENT_TYPE_NODEs, the value contains the publicId and SystemId. For input elements, the value reflects the current value in the element at the time the snapshot was taken.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .htmlrender_webkit_headless_proto_document import HtmlrenderWebkitHeadlessProtoDocument

update_forward_refs(
    HtmlrenderWebkitHeadlessProtoDomTreeNode,
    HtmlrenderWebkitHeadlessProtoDocument=HtmlrenderWebkitHeadlessProtoDocument,
)
