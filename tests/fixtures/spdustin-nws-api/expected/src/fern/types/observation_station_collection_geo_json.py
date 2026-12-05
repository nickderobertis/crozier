

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geo_json_feature_collection_type import GeoJsonFeatureCollectionType
from .json_ld_context import JsonLdContext
from .observation_station_collection_geo_json_features_item import ObservationStationCollectionGeoJsonFeaturesItem
from .pagination_info import PaginationInfo


class ObservationStationCollectionGeoJson(UniversalBaseModel):
    features: typing.List[ObservationStationCollectionGeoJsonFeaturesItem]
    observation_stations: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="observationStations"),
        pydantic.Field(alias="observationStations"),
    ] = None
    pagination: typing.Optional[PaginationInfo] = None
    context: typing_extensions.Annotated[
        typing.Optional[JsonLdContext], FieldMetadata(alias="@context"), pydantic.Field(alias="@context")
    ] = None
    type: GeoJsonFeatureCollectionType

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
