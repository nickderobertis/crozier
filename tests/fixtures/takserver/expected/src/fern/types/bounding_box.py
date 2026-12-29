

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class BoundingBox(UniversalBaseModel):
    min_longitude: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="minLongitude"), pydantic.Field(alias="minLongitude")
    ] = None
    min_latitude: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="minLatitude"), pydantic.Field(alias="minLatitude")
    ] = None
    max_longitude: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="maxLongitude"), pydantic.Field(alias="maxLongitude")
    ] = None
    max_latitude: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="maxLatitude"), pydantic.Field(alias="maxLatitude")
    ] = None
    min_altitude: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="minAltitude"), pydantic.Field(alias="minAltitude")
    ] = None
    max_altitude: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="maxAltitude"), pydantic.Field(alias="maxAltitude")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
