

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_bounding_marker_proto_side import GeostoreBoundingMarkerProtoSide
from .geostore_feature_id_proto import GeostoreFeatureIdProto


class GeostoreBoundingMarkerProto(UniversalBaseModel):
    """
    NOTE: BoundingMarkerProto could be compared against one another by canonicalizing them via GetCanonicalBoundingMarker() in google3/geostore/base/internal/lane.cc. Any fields that don't contribute to the definition of a bounding marker in the real world should be bundled with the annotative fields near the bottom and excluded in GetCanonicalBoundingMarker(). LINT.IfChange
    """

    bounding_marker: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto],
        FieldMetadata(alias="boundingMarker"),
        pydantic.Field(
            alias="boundingMarker",
            description="References to any gcid:physical_lane_marker features that bound this lane or lane connection.",
        ),
    ] = None
    """
    References to any gcid:physical_lane_marker features that bound this lane or lane connection.
    """

    bounding_marker_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="boundingMarkerToken"),
        pydantic.Field(
            alias="boundingMarkerToken",
            description="A token that can be used to identify the version of the data about this bounding marker.",
        ),
    ] = None
    """
    A token that can be used to identify the version of the data about this bounding marker.
    """

    flowline_adjacency_begin_fraction: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="flowlineAdjacencyBeginFraction"),
        pydantic.Field(
            alias="flowlineAdjacencyBeginFraction",
            description="Which part of the flowline does this association refer to? These should be between 0 and 1. These are optionally set, but can be approximated geometrically if they aren’t set. NOTE: These refer to the geometry of this feature.",
        ),
    ] = None
    """
    Which part of the flowline does this association refer to? These should be between 0 and 1. These are optionally set, but can be approximated geometrically if they aren’t set. NOTE: These refer to the geometry of this feature.
    """

    flowline_adjacency_end_fraction: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="flowlineAdjacencyEndFraction"),
        pydantic.Field(alias="flowlineAdjacencyEndFraction"),
    ] = None
    marker_adjacency_begin_fraction: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="markerAdjacencyBeginFraction"),
        pydantic.Field(
            alias="markerAdjacencyBeginFraction",
            description="Which part of the marker track does this association refer to? These should be between 0 and 1. These are optionally set, but can be approximated geometrically if they aren’t set. NOTE: These refer to the geometry of the marker feature.",
        ),
    ] = None
    """
    Which part of the marker track does this association refer to? These should be between 0 and 1. These are optionally set, but can be approximated geometrically if they aren’t set. NOTE: These refer to the geometry of the marker feature.
    """

    marker_adjacency_end_fraction: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="markerAdjacencyEndFraction"),
        pydantic.Field(alias="markerAdjacencyEndFraction"),
    ] = None
    side: typing.Optional[GeostoreBoundingMarkerProtoSide] = pydantic.Field(default=None)
    """
    Which side of the flowline does the marker occur on.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
