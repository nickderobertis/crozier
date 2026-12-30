

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .geostore_feature_id_proto import GeostoreFeatureIdProto
from .repository_annotations_geo_topicality_score import RepositoryAnnotationsGeoTopicalityScore


class RepositoryAnnotationsGeoTopic(UniversalBaseModel):
    """
    GeoTopicality of a document is a set of GeoTopics ordered by their normalized scores.
    """

    address: typing.Optional["GeostoreAddressProto"] = pydantic.Field(default=None)
    """
    Stores parent/container information containing city, province & country.
    """

    component_scores: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryAnnotationsGeoTopicalityScore]],
        FieldMetadata(alias="componentScores"),
        pydantic.Field(
            alias="componentScores",
            description="The raw scores used to calculate the normalized_score. Note that not all these scores may be exposed to the users.",
        ),
    ] = None
    """
    The raw scores used to calculate the normalized_score. Note that not all these scores may be exposed to the users.
    """

    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    A score [0, 1] indicating the confidence.
    """

    dense_city: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="denseCity"),
        pydantic.Field(alias="denseCity", description="Is this a dense city (e.g., population > 100k)?"),
    ] = None
    """
    Is this a dense city (e.g., population > 100k)?
    """

    establishment_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="establishmentType"),
        pydantic.Field(
            alias="establishmentType",
            description="Sub type for POI types like ESTABLISHMENT_POI, ESTABLISHMENT_GROUNDS & ESTABLISHMENT_BUILDING",
        ),
    ] = None
    """
    Sub type for POI types like ESTABLISHMENT_POI, ESTABLISHMENT_GROUNDS & ESTABLISHMENT_BUILDING
    """

    lat_e7: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="latE7"),
        pydantic.Field(alias="latE7", description="Latitude and Longitude of the location."),
    ] = None
    """
    Latitude and Longitude of the location.
    """

    lng_e7: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="lngE7"), pydantic.Field(alias="lngE7")
    ] = None
    location_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="locationName"),
        pydantic.Field(
            alias="locationName", description="Name of the Geographic location. This is the normalized name."
        ),
    ] = None
    """
    Name of the Geographic location. This is the normalized name.
    """

    normalized_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="normalizedScore"),
        pydantic.Field(
            alias="normalizedScore",
            description="A score [0, 1] indicating the likelihood of the location being the GeoTopicality.",
        ),
    ] = None
    """
    A score [0, 1] indicating the likelihood of the location being the GeoTopicality.
    """

    oyster_id: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto],
        FieldMetadata(alias="oysterId"),
        pydantic.Field(alias="oysterId", description="Oyster Feature ID of the location."),
    ] = None
    """
    Oyster Feature ID of the location.
    """

    oyster_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="oysterType"),
        pydantic.Field(alias="oysterType", description="Oyster Feature Type"),
    ] = None
    """
    Oyster Feature Type
    """

    sum_contained_poi_normalized_scores: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="sumContainedPoiNormalizedScores"),
        pydantic.Field(
            alias="sumContainedPoiNormalizedScores",
            description="The sum of the normalized scores of POIs contained within a particular locality.",
        ),
    ] = None
    """
    The sum of the normalized scores of POIs contained within a particular locality.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .geostore_address_proto import GeostoreAddressProto

update_forward_refs(RepositoryAnnotationsGeoTopic, GeostoreAddressProto=GeostoreAddressProto)
