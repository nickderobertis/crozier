

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_feature_id_proto import GeostoreFeatureIdProto
from .geostore_landmark_reference_proto_travel_mode_item import GeostoreLandmarkReferenceProtoTravelModeItem


class GeostoreLandmarkReferenceProto(UniversalBaseModel):
    """
    This protocol buffer represents the association between a segment and a landmark feature. Notes: - References to TYPE_SEGMENT features should always point to the even sibling. - Self-references are allowed but the referencing segment's sibling is required to have a self-reference as well (the above requirement to always reference the even sibling still applies).
    """

    feature_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="featureType"),
        pydantic.Field(
            alias="featureType",
            description="The type of the landmark feature. Allowed types: - TYPE_CARTOGRAPHIC e.g. a putting green or water hazard - TYPE_COMPOUND e.g. - the Empire state building (TYPE_COMPOUND_BUILDING) - a park (TYPE_COMPOUND_GROUNDS) - a section of a retail store (TYPE_COMPOUND_SECTION) - TYPE_ESTABLISHMENT e.g. - the Eiffel Tower (TYPE_ESTABLISHMENT_BUILDING) - a sports field (TYPE_ESTABLISHMENT_GROUNDS) - Starbucks (TYPE_ESTABLISHMENT_POI) - TYPE_INTERSECTION_GROUP e.g. a major intersection - TYPE_NATURAL_FEATURE e.g. a river - TYPE_SEGMENT e.g. a bike trail or train tracks",
        ),
    ] = None
    """
    The type of the landmark feature. Allowed types: - TYPE_CARTOGRAPHIC e.g. a putting green or water hazard - TYPE_COMPOUND e.g. - the Empire state building (TYPE_COMPOUND_BUILDING) - a park (TYPE_COMPOUND_GROUNDS) - a section of a retail store (TYPE_COMPOUND_SECTION) - TYPE_ESTABLISHMENT e.g. - the Eiffel Tower (TYPE_ESTABLISHMENT_BUILDING) - a sports field (TYPE_ESTABLISHMENT_GROUNDS) - Starbucks (TYPE_ESTABLISHMENT_POI) - TYPE_INTERSECTION_GROUP e.g. a major intersection - TYPE_NATURAL_FEATURE e.g. a river - TYPE_SEGMENT e.g. a bike trail or train tracks
    """

    landmark: typing.Optional[GeostoreFeatureIdProto] = pydantic.Field(default=None)
    """
    The feature ID of the landmark feature.
    """

    travel_mode: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreLandmarkReferenceProtoTravelModeItem]],
        FieldMetadata(alias="travelMode"),
        pydantic.Field(alias="travelMode", description="The mode(s) of travel for which this landmark is useful."),
    ] = None
    """
    The mode(s) of travel for which this landmark is useful.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
