

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .media_entity_response_content_type import MediaEntityResponseContentType


class MediaEntityResponse(UniversalBaseModel):
    url: str = pydantic.Field()
    """
    Cached accessible URL
    """

    content_type: typing_extensions.Annotated[
        MediaEntityResponseContentType,
        FieldMetadata(alias="contentType"),
        pydantic.Field(alias="contentType", description="Media type"),
    ]
    """
    Media type
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
