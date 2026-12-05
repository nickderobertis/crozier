

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .alert_collection import AlertCollection
from .alert_collection_geo_json_features_item import AlertCollectionGeoJsonFeaturesItem
from .geo_json_feature_collection_type import GeoJsonFeatureCollectionType
from .json_ld_context import JsonLdContext


class AlertCollectionGeoJson(AlertCollection):
    features: typing.List[AlertCollectionGeoJsonFeaturesItem]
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
