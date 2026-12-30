

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .content_type import ContentType
from .text_content_type import TextContentType


class CreatePasteResponse(UniversalBaseModel):
    url: str
    content_type: typing_extensions.Annotated[
        ContentType, FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ]
    text_content_type: typing_extensions.Annotated[
        typing.Optional[TextContentType],
        FieldMetadata(alias="textContentType"),
        pydantic.Field(alias="textContentType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
