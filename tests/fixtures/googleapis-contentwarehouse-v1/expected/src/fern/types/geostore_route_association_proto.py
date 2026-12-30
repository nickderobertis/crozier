

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_feature_id_proto import GeostoreFeatureIdProto
from .geostore_field_metadata_proto import GeostoreFieldMetadataProto
from .geostore_route_association_proto_display_preference import GeostoreRouteAssociationProtoDisplayPreference
from .geostore_route_association_proto_route_direction import GeostoreRouteAssociationProtoRouteDirection


class GeostoreRouteAssociationProto(UniversalBaseModel):
    """
    This protocol buffer holds metadata about the association between a segment and a route.
    """

    display_preference: typing_extensions.Annotated[
        typing.Optional[GeostoreRouteAssociationProtoDisplayPreference],
        FieldMetadata(alias="displayPreference"),
        pydantic.Field(alias="displayPreference", description="clang-format on"),
    ] = None
    """
    clang-format on
    """

    metadata: typing.Optional[GeostoreFieldMetadataProto] = pydantic.Field(default=None)
    """
    Field-level metadata for the route association.
    """

    route: typing.Optional[GeostoreFeatureIdProto] = pydantic.Field(default=None)
    """
    Identifies the route feature to which this metadata applies. This is one of the routes the segment refers to via the SegmentProto.route field.
    """

    route_direction: typing_extensions.Annotated[
        typing.Optional[GeostoreRouteAssociationProtoRouteDirection],
        FieldMetadata(alias="routeDirection"),
        pydantic.Field(
            alias="routeDirection",
            description="The direction of the TYPE_ROUTE feature in this route association. A small number of countries (mostly just the United States, Mexico, and Canada) use directional routes. For example, in the United States highway US-1 is referred to as US-1 North or US-1 South on the sides where flow of traffic moves in those directions.",
        ),
    ] = None
    """
    The direction of the TYPE_ROUTE feature in this route association. A small number of countries (mostly just the United States, Mexico, and Canada) use directional routes. For example, in the United States highway US-1 is referred to as US-1 North or US-1 South on the sides where flow of traffic moves in those directions.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
