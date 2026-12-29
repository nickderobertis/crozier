

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_type_lat_lng import GoogleTypeLatLng


class AssistantVerticalsHomeautomationProtoPhysicalLocation(UniversalBaseModel):
    address: typing.Optional[str] = None
    geo_location: typing_extensions.Annotated[
        typing.Optional[GoogleTypeLatLng], FieldMetadata(alias="geoLocation"), pydantic.Field(alias="geoLocation")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
