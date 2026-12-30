

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class WwwDocInfoThumbnail(UniversalBaseModel):
    expiration_timestamp_micros: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="expirationTimestampMicros"),
        pydantic.Field(alias="expirationTimestampMicros"),
    ] = None
    height: typing.Optional[int] = None
    type: typing.Optional[int] = pydantic.Field(default=None)
    """
    The type here corresponds to image_base::ThumbnailType defined in image/base/thumbnail-type.proto.
    """

    width: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
