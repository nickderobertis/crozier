

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_content_type import ImageContentType


class ImageContent(UniversalBaseModel):
    type: typing_extensions.Annotated[
        typing.Optional[ImageContentType], FieldMetadata(alias="@type"), pydantic.Field(alias="@type")
    ] = None
    width: typing.Optional[int] = None
    height: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
