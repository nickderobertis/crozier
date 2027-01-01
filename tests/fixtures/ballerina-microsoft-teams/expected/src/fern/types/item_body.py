

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .item_body_content_type import ItemBodyContentType


class ItemBody(UniversalBaseModel):
    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    content_type: typing_extensions.Annotated[
        typing.Optional[ItemBodyContentType],
        FieldMetadata(alias="contentType"),
        pydantic.Field(alias="contentType", description="The type of the content. Possible values are text and html"),
    ] = None
    """
    The type of the content. Possible values are text and html
    """

    content: typing.Optional[str] = pydantic.Field(default=None)
    """
    The content of the item
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
