

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class HtmlrenderWebkitHeadlessProtoDomTreeNodeAttribute(UniversalBaseModel):
    """
    Zero or more attributes for the node.
    """

    html_attribute_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="htmlAttributeType"),
        pydantic.Field(
            alias="htmlAttributeType",
            description="Identifies the HTML attribute type (src, width, height, etc). For a list of possible types refer HtmlAttributeEnum defined in webutil/html/htmlattrenum.h.",
        ),
    ] = None
    """
    Identifies the HTML attribute type (src, width, height, etc). For a list of possible types refer HtmlAttributeEnum defined in webutil/html/htmlattrenum.h.
    """

    name: typing.Optional[str] = None
    value: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
