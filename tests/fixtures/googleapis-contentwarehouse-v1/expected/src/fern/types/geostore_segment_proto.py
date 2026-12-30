

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_applied_speed_limit_proto import GeostoreAppliedSpeedLimitProto
from .geostore_date_time_proto import GeostoreDateTimeProto
from .geostore_feature_id_proto import GeostoreFeatureIdProto
from .geostore_field_metadata_proto import GeostoreFieldMetadataProto
from .geostore_grade_level_proto import GeostoreGradeLevelProto
from .geostore_internal_segment_proto import GeostoreInternalSegmentProto
from .geostore_landmark_reference_proto import GeostoreLandmarkReferenceProto
from .geostore_lane_proto import GeostoreLaneProto
from .geostore_pedestrian_crossing_proto import GeostorePedestrianCrossingProto
from .geostore_restriction_proto import GeostoreRestrictionProto
from .geostore_route_association_proto import GeostoreRouteAssociationProto
from .geostore_segment_proto_barrier import GeostoreSegmentProtoBarrier
from .geostore_segment_proto_bicycle_facility import GeostoreSegmentProtoBicycleFacility
from .geostore_segment_proto_bicycle_safety import GeostoreSegmentProtoBicycleSafety
from .geostore_segment_proto_condition import GeostoreSegmentProtoCondition
from .geostore_segment_proto_construction_status import GeostoreSegmentProtoConstructionStatus
from .geostore_segment_proto_elevation import GeostoreSegmentProtoElevation
from .geostore_segment_proto_endpoint import GeostoreSegmentProtoEndpoint
from .geostore_segment_proto_pedestrian_facility import GeostoreSegmentProtoPedestrianFacility
from .geostore_segment_proto_pedestrian_grade import GeostoreSegmentProtoPedestrianGrade
from .geostore_segment_proto_priority import GeostoreSegmentProtoPriority
from .geostore_segment_proto_ramp_proto import GeostoreSegmentProtoRampProto
from .geostore_segment_proto_surface import GeostoreSegmentProtoSurface
from .geostore_segment_proto_usage import GeostoreSegmentProtoUsage
from .geostore_slope_proto import GeostoreSlopeProto
from .geostore_sweep_proto import GeostoreSweepProto


class GeostoreSegmentProto(UniversalBaseModel):
    """
    --------------------------------------------------------------------------- WARNING - if you add new fields to SegmentProto (or to other protos used by SegmentProto), you need to: - ensure that the ShortSegmentsMerger class (in geostore/tools/internal/mr-mergesegments.cc) is aware of them, otherwise the new fields will be discarded randomly. - consider whether they should be cleared in the ClearFeature() function (in maps/render/process-high-priority-roads.cc) if they are irrelevant for rendering high priority roads at far-out zoom levels. - update the test cases that ensure these two packages know all the SegmentProto fields in both mr-mergesegments_test.cc and maps/render/process-high-priority-roads_test.cc or you will break the VersaTile build. ---------------------------------------------------------------------------
    """

    advisory_maximum_speed: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreAppliedSpeedLimitProto]],
        FieldMetadata(alias="advisoryMaximumSpeed"),
        pydantic.Field(alias="advisoryMaximumSpeed"),
    ] = None
    altitude: typing.Optional[typing.List[float]] = pydantic.Field(default=None)
    """
    RESERVED
    """

    avg_speed_kph: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="avgSpeedKph"),
        pydantic.Field(
            alias="avgSpeedKph",
            description="The average speed that should be expected along this route under normal conditions, in kilometers per hour. (Hopefully we'll replace this with something a lot more sophisticated.)",
        ),
    ] = None
    """
    The average speed that should be expected along this route under normal conditions, in kilometers per hour. (Hopefully we'll replace this with something a lot more sophisticated.)
    """

    avg_speed_kph_metadata: typing_extensions.Annotated[
        typing.Optional[GeostoreFieldMetadataProto],
        FieldMetadata(alias="avgSpeedKphMetadata"),
        pydantic.Field(alias="avgSpeedKphMetadata", description="Field-level metadata for the average speed."),
    ] = None
    """
    Field-level metadata for the average speed.
    """

    barrier: typing.Optional[GeostoreSegmentProtoBarrier] = pydantic.Field(default=None)
    """
    clang-format on
    """

    barrier_metadata: typing_extensions.Annotated[
        typing.Optional[GeostoreFieldMetadataProto],
        FieldMetadata(alias="barrierMetadata"),
        pydantic.Field(alias="barrierMetadata", description="Field-level metadata for the barrier."),
    ] = None
    """
    Field-level metadata for the barrier.
    """

    bicycle_facility: typing_extensions.Annotated[
        typing.Optional[GeostoreSegmentProtoBicycleFacility],
        FieldMetadata(alias="bicycleFacility"),
        pydantic.Field(alias="bicycleFacility", description="clang-format on"),
    ] = None
    """
    clang-format on
    """

    bicycle_safety: typing_extensions.Annotated[
        typing.Optional[GeostoreSegmentProtoBicycleSafety],
        FieldMetadata(alias="bicycleSafety"),
        pydantic.Field(alias="bicycleSafety"),
    ] = None
    condition: typing.Optional[GeostoreSegmentProtoCondition] = None
    condition_metadata: typing_extensions.Annotated[
        typing.Optional[GeostoreFieldMetadataProto],
        FieldMetadata(alias="conditionMetadata"),
        pydantic.Field(alias="conditionMetadata", description="Field-level metadata for the condition."),
    ] = None
    """
    Field-level metadata for the condition.
    """

    construction_begin_date: typing_extensions.Annotated[
        typing.Optional[GeostoreDateTimeProto],
        FieldMetadata(alias="constructionBeginDate"),
        pydantic.Field(
            alias="constructionBeginDate", description="If known, the date that construction is scheduled to begin."
        ),
    ] = None
    """
    If known, the date that construction is scheduled to begin.
    """

    construction_end_date: typing_extensions.Annotated[
        typing.Optional[GeostoreDateTimeProto],
        FieldMetadata(alias="constructionEndDate"),
        pydantic.Field(
            alias="constructionEndDate", description="If known, the date that construction is scheduled to end."
        ),
    ] = None
    """
    If known, the date that construction is scheduled to end.
    """

    construction_status: typing_extensions.Annotated[
        typing.Optional[GeostoreSegmentProtoConstructionStatus],
        FieldMetadata(alias="constructionStatus"),
        pydantic.Field(alias="constructionStatus"),
    ] = None
    construction_status_metadata: typing_extensions.Annotated[
        typing.Optional[GeostoreFieldMetadataProto],
        FieldMetadata(alias="constructionStatusMetadata"),
        pydantic.Field(
            alias="constructionStatusMetadata", description="Field-level metadata for the construction status."
        ),
    ] = None
    """
    Field-level metadata for the construction status.
    """

    covered: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the segment is covered by a roof etc. If this field is missing, the status is unknown.
    """

    distance_to_edge: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="distanceToEdge"),
        pydantic.Field(
            alias="distanceToEdge",
            description="Average distance between the segment's polyline and edge of the road on this side in meters. It need not be equal to the sum of width of all lanes in this direction. This width includes on-street bicycle lanes but excludes off-street lanes such as sidewalks. The edge of the road is the rightmost edge for segments in right side driving countries and leftmost edge for left side driving countries. Width of the road is sum of this and sibling's distance_to_edge.",
        ),
    ] = None
    """
    Average distance between the segment's polyline and edge of the road on this side in meters. It need not be equal to the sum of width of all lanes in this direction. This width includes on-street bicycle lanes but excludes off-street lanes such as sidewalks. The edge of the road is the rightmost edge for segments in right side driving countries and leftmost edge for left side driving countries. Width of the road is sum of this and sibling's distance_to_edge.
    """

    distance_to_edge_metadata: typing_extensions.Annotated[
        typing.Optional[GeostoreFieldMetadataProto],
        FieldMetadata(alias="distanceToEdgeMetadata"),
        pydantic.Field(alias="distanceToEdgeMetadata", description="Field-level metadata for distance_to_edge."),
    ] = None
    """
    Field-level metadata for distance_to_edge.
    """

    edge_follows_segment_begin_fraction: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="edgeFollowsSegmentBeginFraction"),
        pydantic.Field(
            alias="edgeFollowsSegmentBeginFraction",
            description="These indicate for what portion of the segment does the outer curb of the segment follow the segment polyline - i.e., where do the sweep curves connect along the outer curb. If unspecified, may be assumed to be equal to lane retraction, preferring outermost lane.",
        ),
    ] = None
    """
    These indicate for what portion of the segment does the outer curb of the segment follow the segment polyline - i.e., where do the sweep curves connect along the outer curb. If unspecified, may be assumed to be equal to lane retraction, preferring outermost lane.
    """

    edge_follows_segment_end_fraction: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="edgeFollowsSegmentEndFraction"),
        pydantic.Field(alias="edgeFollowsSegmentEndFraction"),
    ] = None
    elevation: typing.Optional[GeostoreSegmentProtoElevation] = pydantic.Field(default=None)
    """
    clang-format on
    """

    elevation_metadata: typing_extensions.Annotated[
        typing.Optional[GeostoreFieldMetadataProto],
        FieldMetadata(alias="elevationMetadata"),
        pydantic.Field(alias="elevationMetadata", description="Field-level metadata for the elevation."),
    ] = None
    """
    Field-level metadata for the elevation.
    """

    endpoint: typing.Optional[GeostoreSegmentProtoEndpoint] = pydantic.Field(default=None)
    """
    clang-format on
    """

    endpoint_metadata: typing_extensions.Annotated[
        typing.Optional[GeostoreFieldMetadataProto],
        FieldMetadata(alias="endpointMetadata"),
        pydantic.Field(alias="endpointMetadata", description="Field-level metadata for the endpoint."),
    ] = None
    """
    Field-level metadata for the endpoint.
    """

    grade_level: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreGradeLevelProto]],
        FieldMetadata(alias="gradeLevel"),
        pydantic.Field(
            alias="gradeLevel",
            description="Detailed information about grade levels along the segment. If a GradeLevelProto is not present for any point (index) along the segment, the default grade level is zero. In between two points (indexes), the grade level of the segment is taken to be the max of the grade levels on either side of it. See gradelevel.proto for semantics of repeated indexes.",
        ),
    ] = None
    """
    Detailed information about grade levels along the segment. If a GradeLevelProto is not present for any point (index) along the segment, the default grade level is zero. In between two points (indexes), the grade level of the segment is taken to be the max of the grade levels on either side of it. See gradelevel.proto for semantics of repeated indexes.
    """

    internal: typing.Optional[GeostoreInternalSegmentProto] = pydantic.Field(default=None)
    """
    Internal-only data.
    """

    interpolation_offset_meters: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="interpolationOffsetMeters"),
        pydantic.Field(
            alias="interpolationOffsetMeters",
            description="If specified, the perpendicular offset in meters from a road segment to an interpolated address along that road segment. See go/synthetic-address-positions.",
        ),
    ] = None
    """
    If specified, the perpendicular offset in meters from a road segment to an interpolated address along that road segment. See go/synthetic-address-positions.
    """

    intersection: typing.Optional[GeostoreFeatureIdProto] = pydantic.Field(default=None)
    """
    The intersection feature corresponding to the destination of this segment. Intersections are used to represent the connectivity between segments. Each intersection stores the segment ids of all the incoming and outgoing segments that meet at that intersection. Turns can be made from this segment to any of the outgoing segments of its intersection, unless there is a restriction that explicitly disallows the turn (see below). Every segment has an intersection object, even if there are no other segments to connect to (i.e., a cul-de-sac or dead end).
    """

    is_max_permitted_speed_derived: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isMaxPermittedSpeedDerived"),
        pydantic.Field(
            alias="isMaxPermittedSpeedDerived",
            description="Specifies whether the max_permitted_speed_kph was derived from a heuristic as opposed to coming from an authoritative source.",
        ),
    ] = None
    """
    Specifies whether the max_permitted_speed_kph was derived from a heuristic as opposed to coming from an authoritative source.
    """

    lane: typing.Optional[typing.List[GeostoreLaneProto]] = pydantic.Field(default=None)
    """
    Detailed information about each lane in this direction, if available. Lanes are numbered from inside of the road outward, i.e. the lane next to the center line has lane_number 0. Note that lanes that are valid for travel in both directions appear in both segments of a segment pair (left turn lanes, one-lane roads, some passing lanes, reversing lanes). Some lanes may not be usable by cars, such as bike lanes. Also, some lanes may not exist along the entire segment, e.g. left- or right-turn lanes that appear just before the intersection.
    """

    legal_maximum_speed: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreAppliedSpeedLimitProto]],
        FieldMetadata(alias="legalMaximumSpeed"),
        pydantic.Field(
            alias="legalMaximumSpeed",
            description="The legal maximum, legal minimum, and advisory (recommended but non-legally binding) maximum speed limits that are permitted on this segment. These should be the segment's legal limits; however, note that it may contain estimated values based on country-wide defaults and other heuristics (see 'AppliedSpeedLimitProto.trust_level'). Before exposing these fields to users as the legal speed limit please consult with Google lawyers.",
        ),
    ] = None
    """
    The legal maximum, legal minimum, and advisory (recommended but non-legally binding) maximum speed limits that are permitted on this segment. These should be the segment's legal limits; however, note that it may contain estimated values based on country-wide defaults and other heuristics (see 'AppliedSpeedLimitProto.trust_level'). Before exposing these fields to users as the legal speed limit please consult with Google lawyers.
    """

    legal_minimum_speed: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreAppliedSpeedLimitProto]],
        FieldMetadata(alias="legalMinimumSpeed"),
        pydantic.Field(alias="legalMinimumSpeed"),
    ] = None
    max_permitted_speed_kph: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxPermittedSpeedKph"),
        pydantic.Field(
            alias="maxPermittedSpeedKph",
            description="The maximum speed that is permitted on this segment, in kilometers per hour. This should be the segment's legal speed limit; however, note that it may contain estimated values based on country-wide defaults and other heuristics (see 'is_max_permitted_speed_derived' below). Before exposing this field to users as the legal speed limit please consult with Google lawyers. ",
        ),
    ] = None
    """
    The maximum speed that is permitted on this segment, in kilometers per hour. This should be the segment's legal speed limit; however, note that it may contain estimated values based on country-wide defaults and other heuristics (see 'is_max_permitted_speed_derived' below). Before exposing this field to users as the legal speed limit please consult with Google lawyers. 
    """

    max_permitted_speed_kph_metadata: typing_extensions.Annotated[
        typing.Optional[GeostoreFieldMetadataProto],
        FieldMetadata(alias="maxPermittedSpeedKphMetadata"),
        pydantic.Field(
            alias="maxPermittedSpeedKphMetadata", description="Field-level metadata for the maximum permitted speed."
        ),
    ] = None
    """
    Field-level metadata for the maximum permitted speed.
    """

    on_right: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="onRight"),
        pydantic.Field(
            alias="onRight",
            description="Specifies whether this segment carries right-hand traffic (cars keep to the right side of the road) instead of left-hand traffic (cars keep to the left side). This is true for US roads and false for UK roads, for example. See go/wikip/Left-_and_right-hand_traffic.",
        ),
    ] = None
    """
    Specifies whether this segment carries right-hand traffic (cars keep to the right side of the road) instead of left-hand traffic (cars keep to the left side). This is true for US roads and false for UK roads, for example. See go/wikip/Left-_and_right-hand_traffic.
    """

    pedestrian_crossing: typing_extensions.Annotated[
        typing.Optional[GeostorePedestrianCrossingProto],
        FieldMetadata(alias="pedestrianCrossing"),
        pydantic.Field(
            alias="pedestrianCrossing",
            description="Defines the pedestrian crossing(s) between the end point of this segment and the start point of this segment's sibling.",
        ),
    ] = None
    """
    Defines the pedestrian crossing(s) between the end point of this segment and the start point of this segment's sibling.
    """

    pedestrian_facility: typing_extensions.Annotated[
        typing.Optional[GeostoreSegmentProtoPedestrianFacility],
        FieldMetadata(alias="pedestrianFacility"),
        pydantic.Field(alias="pedestrianFacility", description="clang-format on"),
    ] = None
    """
    clang-format on
    """

    pedestrian_grade: typing_extensions.Annotated[
        typing.Optional[GeostoreSegmentProtoPedestrianGrade],
        FieldMetadata(alias="pedestrianGrade"),
        pydantic.Field(alias="pedestrianGrade"),
    ] = None
    priority: typing.Optional[GeostoreSegmentProtoPriority] = pydantic.Field(default=None)
    """
    LINT.ThenChange(//depot/google3/maps/pathfinder/pgraph/pgraph-segment-categories.cc)
    """

    priority_metadata: typing_extensions.Annotated[
        typing.Optional[GeostoreFieldMetadataProto],
        FieldMetadata(alias="priorityMetadata"),
        pydantic.Field(alias="priorityMetadata", description="Field-level metadata for the priority."),
    ] = None
    """
    Field-level metadata for the priority.
    """

    ramp: typing.Optional[GeostoreSegmentProtoRampProto] = pydantic.Field(default=None)
    """
    RESERVED
    """

    restriction: typing.Optional[typing.List[GeostoreRestrictionProto]] = pydantic.Field(default=None)
    """
    The set of restrictions that apply to this segment. Restrictions may make a single segment, turn, or more complex maneuver along a set of segments unroutable for the specified travel modes, or may only add penalties or warnings, depending on the restriction type. Turn restrictions are one example of a restriction. By default, turns are allowed onto all outgoing segments from this segment's intersection (including the sibling of this segment, i.e. U-turns are allowed by default). If any of these turns are disallowed they will be listed as "subpath restrictions". A subpath restriction disallows travel on given sequence of segments. In the case of a disallowed turn, the subpath simply consists of the source and destination feature ids. There may also be restrictions that apply to all travel on this segment (e.g. chains required, or closed in winter), or restrictions that just apply to certain lanes (e.g. high occupancy vehicle lanes).
    """

    road_monitor: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreFeatureIdProto]],
        FieldMetadata(alias="roadMonitor"),
        pydantic.Field(
            alias="roadMonitor", description="The road monitors that monitor this segment for traffic violations."
        ),
    ] = None
    """
    The road monitors that monitor this segment for traffic violations.
    """

    road_sign: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreFeatureIdProto]],
        FieldMetadata(alias="roadSign"),
        pydantic.Field(
            alias="roadSign",
            description='The road sign(s) which this segment refers to. These are features of TYPE_ROAD_SIGN that are applicable to this segment. For example, a sign that says "TO KIRKLAND" might apply to several segments on a freeway off-ramp (until the end of the ramp). Note that this field makes it easy to find the signs for a given road segment. The feature for the sign lists the segments that refer to it.',
        ),
    ] = None
    """
    The road sign(s) which this segment refers to. These are features of TYPE_ROAD_SIGN that are applicable to this segment. For example, a sign that says "TO KIRKLAND" might apply to several segments on a freeway off-ramp (until the end of the ramp). Note that this field makes it easy to find the signs for a given road segment. The feature for the sign lists the segments that refer to it.
    """

    route: typing.Optional[typing.List[GeostoreFeatureIdProto]] = pydantic.Field(default=None)
    """
    The route(s) to which this segment belongs.
    """

    route_association: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreRouteAssociationProto]],
        FieldMetadata(alias="routeAssociation"),
        pydantic.Field(
            alias="routeAssociation",
            description="Holds metadata about the associations between this segment and the route features listed in the route field. This metadata need not be present; the only consistency requirement is that every feature ID that appears inside 'route_association' must also appear in the repeated 'route' field. If a route does not appear in route_association, consumers should assume that it has a default initialized RouteAssociationProto.",
        ),
    ] = None
    """
    Holds metadata about the associations between this segment and the route features listed in the route field. This metadata need not be present; the only consistency requirement is that every feature ID that appears inside 'route_association' must also appear in the repeated 'route' field. If a route does not appear in route_association, consumers should assume that it has a default initialized RouteAssociationProto.
    """

    separated_roadways: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="separatedRoadways"),
        pydantic.Field(
            alias="separatedRoadways",
            description="Indicates whether the segment's opposing lanes of traffic are separated from this segment, and hence have been represented in a separate feature. This means that there are two pairs of siblings instead of one.",
        ),
    ] = None
    """
    Indicates whether the segment's opposing lanes of traffic are separated from this segment, and hence have been represented in a separate feature. This means that there are two pairs of siblings instead of one.
    """

    sibling: typing.Optional[GeostoreFeatureIdProto] = pydantic.Field(default=None)
    """
    The other segment of this segment pair (see above). The segment that is referenced by the sibling field refers to this feature back via the same sibling field. Both segment and sibling should have the same properties such as geometry, country code, elevation, level relation, priority etc. Since routes are required to have segment and sibling at the same time, the set of routes on a segment is same to that of the sibling.
    """

    slope: typing.Optional[typing.List[GeostoreSlopeProto]] = pydantic.Field(default=None)
    """
    Each slope instance is tied to a point along the segment polyline (unrelated to the vertices in the segment's polyline) and represents the slope of the segment between that point and the point tied to the next slope istance, or the end of the segment if it's the last slope instance. A segment should have at least one slope.
    """

    surface: typing.Optional[GeostoreSegmentProtoSurface] = pydantic.Field(default=None)
    """
    clang-format on LINT.ThenChange(//depot/google3/geostore/base/proto/lane.proto) Specific lanes may override this segment-level surface type.
    """

    surface_metadata: typing_extensions.Annotated[
        typing.Optional[GeostoreFieldMetadataProto],
        FieldMetadata(alias="surfaceMetadata"),
        pydantic.Field(alias="surfaceMetadata", description="Field-level metadata for the surface."),
    ] = None
    """
    Field-level metadata for the surface.
    """

    sweep: typing.Optional[typing.List[GeostoreSweepProto]] = pydantic.Field(default=None)
    """
    The geometric sweeps between this segment and nearby segments, used for real road width rendering. A sweep describes the surface that connects to segments.
    """

    toll_road: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="tollRoad"),
        pydantic.Field(
            alias="tollRoad",
            description="If this segment is part of a toll road. It would be nice to have data about the toll cost, locations of toll booths, and so forth. Sadly, we don't have this data at this time.",
        ),
    ] = None
    """
    If this segment is part of a toll road. It would be nice to have data about the toll cost, locations of toll booths, and so forth. Sadly, we don't have this data at this time.
    """

    usage: typing.Optional[GeostoreSegmentProtoUsage] = pydantic.Field(default=None)
    """
    clang-format on LINT.ThenChange(//depot/google3/maps/pathfinder/pgraph/pgraph-segment-categories.cc)
    """

    visible_landmark: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreLandmarkReferenceProto]],
        FieldMetadata(alias="visibleLandmark"),
        pydantic.Field(
            alias="visibleLandmark",
            description="A collection of landmarks that are visible when traveling along this segment and useful for wayfinding to users following routes using this segment. The landmark need not be on the segment. Each segment in a pair of siblings specifies its landmarks independently. A landmark applicable to both appears in both.",
        ),
    ] = None
    """
    A collection of landmarks that are visible when traveling along this segment and useful for wayfinding to users following routes using this segment. The landmark need not be on the segment. Each segment in a pair of siblings specifies its landmarks independently. A landmark applicable to both appears in both.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
