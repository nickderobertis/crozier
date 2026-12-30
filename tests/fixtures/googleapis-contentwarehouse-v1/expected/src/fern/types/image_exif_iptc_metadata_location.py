

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ImageExifIptcMetadataLocation(UniversalBaseModel):
    """
    Location of the camera @deprecated: Use location_created instead.
    """

    city: typing.Optional[str] = None
    country: typing.Optional[str] = None
    country_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="countryCode"), pydantic.Field(alias="countryCode")
    ] = None
    state: typing.Optional[str] = None
    sub_location: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="subLocation"), pydantic.Field(alias="subLocation")
    ] = None
    world_region: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="worldRegion"), pydantic.Field(alias="worldRegion")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
