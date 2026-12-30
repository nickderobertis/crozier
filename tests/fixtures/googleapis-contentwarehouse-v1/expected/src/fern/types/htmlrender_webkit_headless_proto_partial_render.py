

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .htmlrender_webkit_headless_proto_cookie import HtmlrenderWebkitHeadlessProtoCookie
from .htmlrender_webkit_headless_proto_image import HtmlrenderWebkitHeadlessProtoImage


class HtmlrenderWebkitHeadlessProtoPartialRender(UniversalBaseModel):
    """
    PartialRenders can be created using the extension API to store the document state and/or create an image at points before the final render.
    """

    cookie: typing.Optional[typing.List[HtmlrenderWebkitHeadlessProtoCookie]] = pydantic.Field(default=None)
    """
    Cookies at the time of snapshot creation.
    """

    current_client_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="currentClientUrl"),
        pydantic.Field(
            alias="currentClientUrl",
            description="Current url as would appear in the web browser's address bar at the time of snapshot creation.",
        ),
    ] = None
    """
    Current url as would appear in the web browser's address bar at the time of snapshot creation.
    """

    document: typing.Optional["HtmlrenderWebkitHeadlessProtoDocument"] = pydantic.Field(default=None)
    """
    Snapshot of the document DOM + Render trees, if requested
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID set by the render extension
    """

    image: typing.Optional[HtmlrenderWebkitHeadlessProtoImage] = pydantic.Field(default=None)
    """
    Image of the render, if requested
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
    HtmlrenderWebkitHeadlessProtoPartialRender,
    HtmlrenderWebkitHeadlessProtoDocument=HtmlrenderWebkitHeadlessProtoDocument,
    HtmlrenderWebkitHeadlessProtoDomTreeNode=HtmlrenderWebkitHeadlessProtoDomTreeNode,
)
