

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .htmlrender_webkit_headless_proto_box import HtmlrenderWebkitHeadlessProtoBox


class HtmlrenderWebkitHeadlessProtoRenderTreeNodeInlineTextBox(UniversalBaseModel):
    """
    For text nodes, individual lines of text. This repeats rendered_text with more specific bounding boxes.
    """

    box: typing.Optional[HtmlrenderWebkitHeadlessProtoBox] = None
    rendered_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="renderedText"), pydantic.Field(alias="renderedText")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
