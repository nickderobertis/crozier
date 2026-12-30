

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_bounding_marker_proto import GeostoreBoundingMarkerProto
from .geostore_curve_connection_proto import GeostoreCurveConnectionProto
from .geostore_feature_id_proto import GeostoreFeatureIdProto
from .geostore_flow_line_proto import GeostoreFlowLineProto


class GeostoreLaneProtoLaneConnection(UniversalBaseModel):
    bounding_marker: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreBoundingMarkerProto]],
        FieldMetadata(alias="boundingMarker"),
        pydantic.Field(
            alias="boundingMarker",
            description="References to any gcid:physical_lane_marker features that bound this lane connection.",
        ),
    ] = None
    """
    References to any gcid:physical_lane_marker features that bound this lane connection.
    """

    connection_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="connectionToken"),
        pydantic.Field(
            alias="connectionToken",
            description="A token that can be used to identify the version of the data about this lane connection.",
        ),
    ] = None
    """
    A token that can be used to identify the version of the data about this lane connection.
    """

    curve: typing.Optional[GeostoreCurveConnectionProto] = pydantic.Field(default=None)
    """
    Specifies how the flowline should be synthesized in this connection region. If unspecified, heuristics may be used to pick a sweep shape based on retraction values or neighboring curves.
    """

    flow: typing.Optional[GeostoreFlowLineProto] = pydantic.Field(default=None)
    """
    The most logical path for the center of an object to travel along within the lane connection. Typically, this is the lane connection's center line, but doesn't have to be.
    """

    lane_number: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="laneNumber"),
        pydantic.Field(
            alias="laneNumber",
            description="This is the lane number on the target segment. This field is not set if the target segment doesn't have lanes, or we don't know the exact connectivity.",
        ),
    ] = None
    """
    This is the lane number on the target segment. This field is not set if the target segment doesn't have lanes, or we don't know the exact connectivity.
    """

    primary_connection: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="primaryConnection"),
        pydantic.Field(
            alias="primaryConnection",
            description="True if this connects to the unique, natural continuation of the current lane. At most one LaneConnection per lane can have this field set true. This attribute is of interest to ADAS providers as a hint to which lane a vehicle is likely to follow, in the absence of other information about the vehicle's planned path.",
        ),
    ] = None
    """
    True if this connects to the unique, natural continuation of the current lane. At most one LaneConnection per lane can have this field set true. This attribute is of interest to ADAS providers as a hint to which lane a vehicle is likely to follow, in the absence of other information about the vehicle's planned path.
    """

    segment: typing.Optional[GeostoreFeatureIdProto] = pydantic.Field(default=None)
    """
    This reference to the other segment is weak, since strong would blow up bounds of all segments.
    """

    yield_to_other_connections: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="yieldToOtherConnections"),
        pydantic.Field(
            alias="yieldToOtherConnections",
            description="The inverse of the primary connection bit that provides a hint that this connection is part of a merge and a vehicle following this connection should yield to vehicles following other incoming connections.",
        ),
    ] = None
    """
    The inverse of the primary connection bit that provides a hint that this connection is part of a merge and a vehicle following this connection should yield to vehicles following other incoming connections.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
