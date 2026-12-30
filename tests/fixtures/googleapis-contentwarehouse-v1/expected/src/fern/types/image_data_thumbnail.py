

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_data_thumbnail_type import ImageDataThumbnailType


class ImageDataThumbnail(UniversalBaseModel):
    expiration_timestamp_micros: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="expirationTimestampMicros"),
        pydantic.Field(
            alias="expirationTimestampMicros",
            description="The thumbnail is guaranteed to be kept in the serving system until the expiration timestamp has passed, in microseconds.",
        ),
    ] = None
    """
    The thumbnail is guaranteed to be kept in the serving system until the expiration timestamp has passed, in microseconds.
    """

    height: typing.Optional[int] = None
    mime_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="mimeType"), pydantic.Field(alias="mimeType")
    ] = None
    size: typing.Optional[int] = None
    type: typing.Optional[ImageDataThumbnailType] = None
    width: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
