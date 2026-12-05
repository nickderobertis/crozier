

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geo_json_feature import GeoJsonFeature
from .geo_json_feature_collection_type import GeoJsonFeatureCollectionType
from .json_ld_context import JsonLdContext


class GeoJsonFeatureCollection(UniversalBaseModel):
    """
    A GeoJSON feature collection. Please refer to IETF RFC 7946 for information on the GeoJSON format.
    """

    context: typing_extensions.Annotated[
        typing.Optional[JsonLdContext], FieldMetadata(alias="@context"), pydantic.Field(alias="@context")
    ] = None
    type: GeoJsonFeatureCollectionType
    features: typing.List[GeoJsonFeature]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
