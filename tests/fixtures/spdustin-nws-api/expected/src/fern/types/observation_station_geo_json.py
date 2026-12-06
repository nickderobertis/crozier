

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geo_json_feature_type import GeoJsonFeatureType
from .geo_json_geometry import GeoJsonGeometry
from .json_ld_context import JsonLdContext
from .observation_station import ObservationStation


class ObservationStationGeoJson(UniversalBaseModel):
    properties: ObservationStation
    context: typing_extensions.Annotated[
        typing.Optional[JsonLdContext], FieldMetadata(alias="@context"), pydantic.Field(alias="@context")
    ] = None
    id: typing.Optional[str] = None
    type: GeoJsonFeatureType
    geometry: typing.Optional[GeoJsonGeometry] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
