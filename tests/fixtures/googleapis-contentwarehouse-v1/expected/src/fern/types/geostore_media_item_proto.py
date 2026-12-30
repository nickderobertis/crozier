

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_media_item_proto_media_format import GeostoreMediaItemProtoMediaFormat
from .geostore_media_item_proto_media_size import GeostoreMediaItemProtoMediaSize


class GeostoreMediaItemProto(UniversalBaseModel):
    """
    Media item attached to an element of price list.
    """

    google_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="googleUrl"),
        pydantic.Field(
            alias="googleUrl",
            description="The FIFE url associated with the media. NOTE: This FIFE URL must be PII-free, see go/product-catalogue-photo-storage",
        ),
    ] = None
    """
    The FIFE url associated with the media. NOTE: This FIFE URL must be PII-free, see go/product-catalogue-photo-storage
    """

    media_format: typing_extensions.Annotated[
        typing.Optional[GeostoreMediaItemProtoMediaFormat],
        FieldMetadata(alias="mediaFormat"),
        pydantic.Field(alias="mediaFormat"),
    ] = None
    media_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mediaKey"),
        pydantic.Field(
            alias="mediaKey",
            description="The mediaKey associated with the media. NOTE: This media key must be PII-free, see go/product-catalogue-photo-storage",
        ),
    ] = None
    """
    The mediaKey associated with the media. NOTE: This media key must be PII-free, see go/product-catalogue-photo-storage
    """

    media_size: typing_extensions.Annotated[
        typing.Optional[GeostoreMediaItemProtoMediaSize],
        FieldMetadata(alias="mediaSize"),
        pydantic.Field(alias="mediaSize"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
