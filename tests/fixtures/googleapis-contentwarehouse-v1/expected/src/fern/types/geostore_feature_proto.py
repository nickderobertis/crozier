

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .geostore_access_point_proto import GeostoreAccessPointProto
from .geostore_anchored_geometry_proto import GeostoreAnchoredGeometryProto
from .geostore_attachments_attachment_proto import GeostoreAttachmentsAttachmentProto
from .geostore_attribute_proto import GeostoreAttributeProto
from .geostore_best_locale_proto import GeostoreBestLocaleProto
from .geostore_border_proto import GeostoreBorderProto
from .geostore_building_proto import GeostoreBuildingProto
from .geostore_business_chain_proto import GeostoreBusinessChainProto
from .geostore_cell_covering_proto import GeostoreCellCoveringProto
from .geostore_data_source_proto import GeostoreDataSourceProto
from .geostore_display_data_proto import GeostoreDisplayDataProto
from .geostore_disputed_area_proto import GeostoreDisputedAreaProto
from .geostore_doodle_proto import GeostoreDoodleProto
from .geostore_elevation_model_proto import GeostoreElevationModelProto
from .geostore_elevation_proto import GeostoreElevationProto
from .geostore_entrance_proto import GeostoreEntranceProto
from .geostore_entrance_reference_proto import GeostoreEntranceReferenceProto
from .geostore_establishment_proto import GeostoreEstablishmentProto
from .geostore_existence_proto import GeostoreExistenceProto
from .geostore_feature_id_proto import GeostoreFeatureIdProto
from .geostore_feature_metadata_proto import GeostoreFeatureMetadataProto
from .geostore_feature_proto_type import GeostoreFeatureProtoType
from .geostore_geometry_store_reference_proto import GeostoreGeometryStoreReferenceProto
from .geostore_geopolitical_geometry_proto import GeostoreGeopoliticalGeometryProto
from .geostore_geopolitical_proto import GeostoreGeopoliticalProto
from .geostore_html_text_proto import GeostoreHtmlTextProto
from .geostore_inferred_geometry_proto import GeostoreInferredGeometryProto
from .geostore_internal_feature_proto import GeostoreInternalFeatureProto
from .geostore_intersection_group_proto import GeostoreIntersectionGroupProto
from .geostore_intersection_proto import GeostoreIntersectionProto
from .geostore_knowledge_graph_reference_proto import GeostoreKnowledgeGraphReferenceProto
from .geostore_lane_marker_proto import GeostoreLaneMarkerProto
from .geostore_level_proto import GeostoreLevelProto
from .geostore_locale_proto import GeostoreLocaleProto
from .geostore_logical_border_proto import GeostoreLogicalBorderProto
from .geostore_name_proto import GeostoreNameProto
from .geostore_ontology_raw_g_concept_instance_container_proto import GeostoreOntologyRawGConceptInstanceContainerProto
from .geostore_operations_proto import GeostoreOperationsProto
from .geostore_parking_proto import GeostoreParkingProto
from .geostore_point_proto import GeostorePointProto
from .geostore_political_proto import GeostorePoliticalProto
from .geostore_poly_line_proto import GeostorePolyLineProto
from .geostore_polygon_proto import GeostorePolygonProto
from .geostore_pose_proto import GeostorePoseProto
from .geostore_property_value_status_proto import GeostorePropertyValueStatusProto
from .geostore_rank_details_proto import GeostoreRankDetailsProto
from .geostore_rect_proto import GeostoreRectProto
from .geostore_regulated_area_proto import GeostoreRegulatedAreaProto
from .geostore_relation_proto import GeostoreRelationProto
from .geostore_restriction_group_proto import GeostoreRestrictionGroupProto
from .geostore_road_monitor_proto import GeostoreRoadMonitorProto
from .geostore_road_sign_proto import GeostoreRoadSignProto
from .geostore_route_proto import GeostoreRouteProto
from .geostore_school_district_proto import GeostoreSchoolDistrictProto
from .geostore_segment_path_proto import GeostoreSegmentPathProto
from .geostore_segment_proto import GeostoreSegmentProto
from .geostore_ski_boundary_proto import GeostoreSkiBoundaryProto
from .geostore_ski_lift_proto import GeostoreSkiLiftProto
from .geostore_ski_trail_proto import GeostoreSkiTrailProto
from .geostore_social_reference_proto import GeostoreSocialReferenceProto
from .geostore_source_info_proto import GeostoreSourceInfoProto
from .geostore_three_dimensional_model_proto import GeostoreThreeDimensionalModelProto
from .geostore_timezone_proto import GeostoreTimezoneProto
from .geostore_toll_cluster_proto import GeostoreTollClusterProto
from .geostore_track_proto import GeostoreTrackProto
from .geostore_transit_line_proto import GeostoreTransitLineProto
from .geostore_transit_line_variant_proto import GeostoreTransitLineVariantProto
from .geostore_transit_station_proto import GeostoreTransitStationProto
from .geostore_url_proto import GeostoreUrlProto
from .geostore_vertical_ordering_proto import GeostoreVerticalOrderingProto
from .proto2bridge_message_set import Proto2BridgeMessageSet


class GeostoreFeatureProto(UniversalBaseModel):
    """
    Every entry in the GeoStore database is called a "feature". A feature is represented as a discriminated union of all the different feature types, where the actual feature type is specified by the "type" field. There are also various fields that are meaningful for most or all feature types, such as bounding regions and names. Every feature has a globally unique id that can be used to refer to it from other features.
    """

    access_point: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreAccessPointProto]],
        FieldMetadata(alias="accessPoint"),
        pydantic.Field(
            alias="accessPoint",
            description='Optional access point information. Access points hold detailed information about routing endpoints. For example, the main Google office is at "1600 Amphitheatre Parkway". The feature representing that office has a polygon, a center, and an address with components for the street number, route, locality, etc. The access point information, on the other hand, identifies the specific segment, the latitude/longitude of the driveway, and so forth.',
        ),
    ] = None
    """
    Optional access point information. Access points hold detailed information about routing endpoints. For example, the main Google office is at "1600 Amphitheatre Parkway". The feature representing that office has a polygon, a center, and an address with components for the street number, route, locality, etc. The access point information, on the other hand, identifies the specific segment, the latitude/longitude of the driveway, and so forth.
    """

    address: typing.Optional[typing.List["GeostoreAddressProto"]] = pydantic.Field(default=None)
    """
    Address for this feature. A Geo Schema address is designed to model a mailing address, so only features that have mailing addresses in the real world may have addresses. Each feature should have only one address. If you want to describe the geographic location of a feature which does not have a mailing address with respect to other well-known features, some other schema constructs should be used. Note that the field is defined as repeated though features that use this field with its intended semantics are constrained to have a single address even if they may have multiple mailing addresses in the real world. The “single address” rule is enforced by lint. Current exceptions to the single address rule and mailing address rule are described in the g3doc. Bear note that the schema team is actively working on eliminating these exceptions. http://go/geo-addresses Note the following conventions: - Addresses follow the postal hierarchy, not the political hierarchy. Addresses may have components that refer to political entities when those entities also appear in the postal hierarchy. - As stated previously, but it bears repeating, addresses on features are mailing addresses. In many cases the physical address and the mailing address are the same but the address stored on a feature represents the mailing address of the feature. An example of a non-physical mailing address would be a PO Box. - These addresses are commonly defined and verifiable by a governmental authority (e.g. the United States Postal Service in the United States, Royal Mail in the United Kingdom, Correios in Brazil, etc.) and should follow conventions and rules defined by those authorities.
    """

    anchored_geometry: typing_extensions.Annotated[
        typing.Optional[GeostoreAnchoredGeometryProto],
        FieldMetadata(alias="anchoredGeometry"),
        pydantic.Field(
            alias="anchoredGeometry", description="Represents information about the feature’s anchored geometry."
        ),
    ] = None
    """
    Represents information about the feature’s anchored geometry.
    """

    associated_ev_charging_station: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreFeatureIdProto]],
        FieldMetadata(alias="associatedEvChargingStation"),
        pydantic.Field(alias="associatedEvChargingStation"),
    ] = None
    attachment: typing.Optional[typing.List[GeostoreAttachmentsAttachmentProto]] = pydantic.Field(default=None)
    """
    The collection of attachments for this feature. Documentation: http://go/geo-attachments
    """

    attribute: typing.Optional[typing.List[GeostoreAttributeProto]] = pydantic.Field(default=None)
    """
    ** DEPRECATED ** A list of attributes that describe defined aspects of this feature. An attribute must be a concrete, high quality, and editable piece of information about a feature, and must be used on some general consumer facing Google property. The data types used for attributes must be primitive types or reusable in a generic manner.
    """

    best_locale: typing_extensions.Annotated[
        typing.Optional[GeostoreBestLocaleProto],
        FieldMetadata(alias="bestLocale"),
        pydantic.Field(alias="bestLocale", description="Describes the best-match locale for this feature."),
    ] = None
    """
    Describes the best-match locale for this feature.
    """

    border: typing.Optional[GeostoreBorderProto] = None
    bound: typing.Optional[GeostoreRectProto] = pydantic.Field(default=None)
    """
    A latitude-longitude rectangle used by bucketing MapReduces. See the documentation on bucketing MapReduce for details. This field can be a source of confusion. Because it is called "bound", it is often assumed that it is a tight bound on the geometry but it can be (and often is) much larger. If a tight bound is needed then use the standard GetFeatureGeometryBound() function instead. To be more explicit, if you are using this field for *anything* else than a bucketing MapReduce, you are doing the wrong thing. Not all features are required to have bounding boxes. See geostore::IsBoundRequiredForFeatureType() for the list of feature types required to have a bounding box. This bound field will be updated when a feature changes in MapFacts to include its geometry. Also, a GeoSchema pipeline, go/geo-schema-pipelines-docs#expand-bounds runs periodically to update the field for strong references from other features. Therefore, most editors don't need to edit this field explicitly. See go/geo-changes:no-edit-for-feature-bound for the details.
    """

    building: typing.Optional[GeostoreBuildingProto] = None
    business_chain: typing_extensions.Annotated[
        typing.Optional[GeostoreBusinessChainProto],
        FieldMetadata(alias="businessChain"),
        pydantic.Field(
            alias="businessChain", description="Data specific to business chain features, e.g., Canonical GConcepts."
        ),
    ] = None
    """
    Data specific to business chain features, e.g., Canonical GConcepts.
    """

    center: typing.Optional[GeostorePointProto] = pydantic.Field(default=None)
    """
    The conceptual center of the feature, used for routing. For cities, this would be the center of the downtown, or maybe the location of city hall. For states and countries it might be the capital city. Most feature types will not have a conceptual center - by default, routing will use the centroid of the feature's geometry. If you need a feature center point consider using GetFeatureGeometryCenter() function from geostore/base/public/feature.h rather than reading from this field directly.
    """

    child: typing.Optional[typing.List[GeostoreFeatureIdProto]] = pydantic.Field(default=None)
    """
    Features can define themselves as a collection of other features. For example, a route is a collection of road segments, and a feature for the "Great Lakes" could be defined as lakes Superior, Michigan, Huron, Erie, and Ontario. It is not recommended to design a multi level tree using the child field to build up a feature because it requires fetching many features to see the details of the feature. In practice this is used to model archipelago, route, transit (agencies, lines, trips, departures), and river features. The geometry of a feature is implicitly defined by its children, so if a feature has children then it should not have any points, polylines, or polygons. In general, this field should not be used to represent political or postal hierarchies. For example, a county would not list its cities as children, because the county is not defined in terms of its cities (it also contains unincorporated areas, etc.).
    """

    covering: typing.Optional[GeostoreCellCoveringProto] = pydantic.Field(default=None)
    """
    S2 cell coverings for this feature. See util/geometry/s2cell_union.h for more information about S2 cells. Coverings are useful for quick containment or intersection tests. S2 covering that consists of cells that intersect with the feature.
    """

    data_source: typing_extensions.Annotated[
        typing.Optional[GeostoreDataSourceProto], FieldMetadata(alias="dataSource"), pydantic.Field(alias="dataSource")
    ] = None
    display_data: typing_extensions.Annotated[
        typing.Optional[GeostoreDisplayDataProto],
        FieldMetadata(alias="displayData"),
        pydantic.Field(alias="displayData", description="Data used to render this feature on a map."),
    ] = None
    """
    Data used to render this feature on a map.
    """

    disputed_area: typing_extensions.Annotated[
        typing.Optional[GeostoreDisputedAreaProto],
        FieldMetadata(alias="disputedArea"),
        pydantic.Field(
            alias="disputedArea",
            description="Represents information about disputed areas. Only TYPE_DISPUTED_AREA features should have the field set.",
        ),
    ] = None
    """
    Represents information about disputed areas. Only TYPE_DISPUTED_AREA features should have the field set.
    """

    doodle: typing.Optional[GeostoreDoodleProto] = pydantic.Field(default=None)
    """
    ** DEPRECATED **
    """

    elevation: typing.Optional[GeostoreElevationProto] = None
    elevation_model: typing_extensions.Annotated[
        typing.Optional[GeostoreElevationModelProto],
        FieldMetadata(alias="elevationModel"),
        pydantic.Field(
            alias="elevationModel", description="Captures elevation data used on TYPE_DIGITAL_ELEVATION_MODEL features."
        ),
    ] = None
    """
    Captures elevation data used on TYPE_DIGITAL_ELEVATION_MODEL features.
    """

    entrance: typing.Optional[GeostoreEntranceProto] = None
    establishment: typing.Optional[GeostoreEstablishmentProto] = pydantic.Field(default=None)
    """
    Also allowed on TYPE_BUSINESS_CHAIN and TYPE_TRANSIT_AGENCY features, to model the feature's phone number(s). Other fields within EstablishmentProto are not permitted on non-TYPE_ESTABLISHMENT features.
    """

    exempt_regulated_area: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreFeatureIdProto]],
        FieldMetadata(alias="exemptRegulatedArea"),
        pydantic.Field(
            alias="exemptRegulatedArea",
            description="A list of feature ids of polygon based restrictions that do not apply to this feature. This may only include features of TYPE_REGULATED_AREA that also have a feature.regulated_area.restriction field defined. Setting this field opts the feature out of all restrictions set on that regulated area.",
        ),
    ] = None
    """
    A list of feature ids of polygon based restrictions that do not apply to this feature. This may only include features of TYPE_REGULATED_AREA that also have a feature.regulated_area.restriction field defined. Setting this field opts the feature out of all restrictions set on that regulated area.
    """

    future_geometry: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto],
        FieldMetadata(alias="futureGeometry"),
        pydantic.Field(
            alias="futureGeometry",
            description="Specifies the TYPE_FUTURE_GEOMETRY whose geometry will replace this feature's geometry. If this field is populated, the referenced future geometry must have a future_geometry_for referencing this feature.",
        ),
    ] = None
    """
    Specifies the TYPE_FUTURE_GEOMETRY whose geometry will replace this feature's geometry. If this field is populated, the referenced future geometry must have a future_geometry_for referencing this feature.
    """

    future_geometry_for: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto],
        FieldMetadata(alias="futureGeometryFor"),
        pydantic.Field(
            alias="futureGeometryFor",
            description="Specifies the feature that this feature's geometry will replace. If this field is populated, the referenced feature must have a future_geometry reference back to this feature. This field is only allowed (and required) for TYPE_FUTURE_GEOMETRY features.",
        ),
    ] = None
    """
    Specifies the feature that this feature's geometry will replace. If this field is populated, the referenced feature must have a future_geometry reference back to this feature. This field is only allowed (and required) for TYPE_FUTURE_GEOMETRY features.
    """

    geometry3d: typing.Optional[GeostoreGeometryStoreReferenceProto] = pydantic.Field(default=None)
    """
    Geometry Store ID and materialized geometry representing the feature's physical shape in the world.
    """

    geometry_precision_meters: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="geometryPrecisionMeters"),
        pydantic.Field(
            alias="geometryPrecisionMeters",
            description="If set, the feature's actual location can be assumed to be somewhere within a circle of this radius, centered on the feature's location. More information on this field at go/gpm-definition-update. NOTE: Only applicable to features with 'point' geometry. Please contact geo-schema-team@ if you have non-point use cases for which this field would be useful.",
        ),
    ] = None
    """
    If set, the feature's actual location can be assumed to be somewhere within a circle of this radius, centered on the feature's location. More information on this field at go/gpm-definition-update. NOTE: Only applicable to features with 'point' geometry. Please contact geo-schema-team@ if you have non-point use cases for which this field would be useful.
    """

    geopolitical: typing.Optional[GeostoreGeopoliticalProto] = None
    geopolitical_geometry: typing_extensions.Annotated[
        typing.Optional[GeostoreGeopoliticalGeometryProto],
        FieldMetadata(alias="geopoliticalGeometry"),
        pydantic.Field(
            alias="geopoliticalGeometry",
            description="Geopolitical (unsimplified) polygons for a feature for different geopolitical use cases.",
        ),
    ] = None
    """
    Geopolitical (unsimplified) polygons for a feature for different geopolitical use cases.
    """

    html_text: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreHtmlTextProto]],
        FieldMetadata(alias="htmlText"),
        pydantic.Field(
            alias="htmlText",
            description="** DEPRECATED ** Features can have zero or more HTML texts associated with them. These might be HTML balloons used by Google Earth, for example.",
        ),
    ] = None
    """
    ** DEPRECATED ** Features can have zero or more HTML texts associated with them. These might be HTML balloons used by Google Earth, for example.
    """

    id: typing.Optional[GeostoreFeatureIdProto] = pydantic.Field(default=None)
    """
    The globally unique id for this feature.
    """

    inferred_geometry: typing_extensions.Annotated[
        typing.Optional[GeostoreInferredGeometryProto],
        FieldMetadata(alias="inferredGeometry"),
        pydantic.Field(alias="inferredGeometry"),
    ] = None
    interior_covering: typing_extensions.Annotated[
        typing.Optional[GeostoreCellCoveringProto],
        FieldMetadata(alias="interiorCovering"),
        pydantic.Field(
            alias="interiorCovering",
            description="S2 interior covering that consists of cells completely enclosed within the feature's geometry (for features with polygonal geometry).",
        ),
    ] = None
    """
    S2 interior covering that consists of cells completely enclosed within the feature's geometry (for features with polygonal geometry).
    """

    internal: typing.Optional[GeostoreInternalFeatureProto] = pydantic.Field(default=None)
    """
    Additional internal feature-level attributes that may be set by data providers to be used inside the Geo Data infrastructure. This field should never be present in the output of the Geo Data infrastructure that read-only clients consume.
    """

    intersection: typing.Optional[GeostoreIntersectionProto] = None
    intersection_group: typing_extensions.Annotated[
        typing.Optional[GeostoreIntersectionGroupProto],
        FieldMetadata(alias="intersectionGroup"),
        pydantic.Field(alias="intersectionGroup"),
    ] = None
    kg_property: typing_extensions.Annotated[
        typing.Optional[typing.List["FreebasePropertyValue"]],
        FieldMetadata(alias="kgProperty"),
        pydantic.Field(
            alias="kgProperty",
            description="Properties that apply to this feature whose schema is defined in the Knowledge Graph schema (see https://hume.google.com/graph/schema). Not all properties that exist in the KG schema can be asserted via this mechanism. The set of properties that are allowed to be set on a feature depends on the feature's GConcepts (and feature type). For instance, only gcid:country features may have the /geo/type/country/president property (made up example, since that property doesn't actually exist in the KG schema). GConcept hierarchy is taken into account for deciding the set of allowed properties. Additionally, the specific properties allowed are further constrained by the list specified at go/kg-property-allowlist. NOTE: not all types of properties are allowed to appear in the Geo Schema. For now, we limit ourselves to properties whose value type is TYPE_BOOL, TYPE_COMPOUND, TYPE_DATETIME, TYPE_FLOAT, TYPE_ID, TYPE_INT, TYPE_NESTED_STRUCT, TYPE_TEXT, or TYPE_URI. NOTE(b/35039936): We are in the process of changing how a KG property with multiple values is stored in this field. Currently, such a KG property is stored in a single instance of the kg_property field. However, we will be changing this so that each value will be stored in its own instance of kg_property. Any client that wants to read from this field should be prepared to read data represented in either format. See b/35039936 or the announcement at http://g/geo-schema-announce/7IXR3Fex8to/7yFyT5UoAwAJ for an example and more details. The mechanism to assert that a KG property has no value is via the property_value_status field below. freebase.PropertyValue.value_status is not allowed be set here for consistency reason.",
        ),
    ] = None
    """
    Properties that apply to this feature whose schema is defined in the Knowledge Graph schema (see https://hume.google.com/graph/schema). Not all properties that exist in the KG schema can be asserted via this mechanism. The set of properties that are allowed to be set on a feature depends on the feature's GConcepts (and feature type). For instance, only gcid:country features may have the /geo/type/country/president property (made up example, since that property doesn't actually exist in the KG schema). GConcept hierarchy is taken into account for deciding the set of allowed properties. Additionally, the specific properties allowed are further constrained by the list specified at go/kg-property-allowlist. NOTE: not all types of properties are allowed to appear in the Geo Schema. For now, we limit ourselves to properties whose value type is TYPE_BOOL, TYPE_COMPOUND, TYPE_DATETIME, TYPE_FLOAT, TYPE_ID, TYPE_INT, TYPE_NESTED_STRUCT, TYPE_TEXT, or TYPE_URI. NOTE(b/35039936): We are in the process of changing how a KG property with multiple values is stored in this field. Currently, such a KG property is stored in a single instance of the kg_property field. However, we will be changing this so that each value will be stored in its own instance of kg_property. Any client that wants to read from this field should be prepared to read data represented in either format. See b/35039936 or the announcement at http://g/geo-schema-announce/7IXR3Fex8to/7yFyT5UoAwAJ for an example and more details. The mechanism to assert that a KG property has no value is via the property_value_status field below. freebase.PropertyValue.value_status is not allowed be set here for consistency reason.
    """

    knowledge_graph_reference: typing_extensions.Annotated[
        typing.Optional[GeostoreKnowledgeGraphReferenceProto],
        FieldMetadata(alias="knowledgeGraphReference"),
        pydantic.Field(alias="knowledgeGraphReference", description="RESERVED"),
    ] = None
    """
    RESERVED
    """

    lane_marker: typing_extensions.Annotated[
        typing.Optional[GeostoreLaneMarkerProto], FieldMetadata(alias="laneMarker"), pydantic.Field(alias="laneMarker")
    ] = None
    level: typing.Optional[GeostoreLevelProto] = pydantic.Field(default=None)
    """
    Represents information about TYPE_LEVEL features.
    """

    locale: typing.Optional[GeostoreLocaleProto] = None
    logical_border: typing_extensions.Annotated[
        typing.Optional[GeostoreLogicalBorderProto],
        FieldMetadata(alias="logicalBorder"),
        pydantic.Field(alias="logicalBorder"),
    ] = None
    metadata: typing.Optional[GeostoreFeatureMetadataProto] = pydantic.Field(default=None)
    """
    Metadata about this particular feature. Metadata is managed internally by the Geo Data Infrastructure and in general should not be set by clients. Features that don't ultimately come from the Geo repository (MapFacts) won't have any metadata set.
    """

    name: typing.Optional[typing.List[GeostoreNameProto]] = pydantic.Field(default=None)
    """
    The name(s) of this feature. A feature may have different names in different languages, colloquial or "vanity" names, etc.
    """

    operations: typing.Optional[GeostoreOperationsProto] = pydantic.Field(default=None)
    """
    Information about this feature's operations, e.g. when this feature is temporarily closed. NOTE: for legacy reasons, some closure-specifc information (e.g. permanent closure reason) lives in ExistenceProto instead. In the future, such information should move here in OperationsProto.
    """

    original_id: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureIdProto],
        FieldMetadata(alias="originalId"),
        pydantic.Field(
            alias="originalId",
            description="This field is used internally by the pipeline for id stability. It should not be set by individual importers, nor should it be read by consumer clients. In particular, this field will not be present in features read or snapshotted from the Mapfacts Repository.",
        ),
    ] = None
    """
    This field is used internally by the pipeline for id stability. It should not be set by individual importers, nor should it be read by consumer clients. In particular, this field will not be present in features read or snapshotted from the Mapfacts Repository.
    """

    parent: typing.Optional[typing.List[GeostoreFeatureIdProto]] = None
    parking: typing.Optional[GeostoreParkingProto] = pydantic.Field(default=None)
    """
    Describes parking details for the feature.
    """

    point: typing.Optional[typing.List[GeostorePointProto]] = pydantic.Field(default=None)
    """
    Defines the geometry of the feature. The geometry may be specified as an arbitrary union of points, poses, polylines, tracks, and polygons. Points, poses, polylines, and tracks are assumed to represent regions of unspecified size or width rather than regions of zero area. Most features should have some sort of geometry. Geometry may be synthesized if none is available (e.g., polygons for postal codes). The synthetic_geometry flag should be set in that case. Point is currently enforced as a non-repeating field for all feature types, though it is defined as repeating in case future modeling requires multiple points. The number of allowed polylines, tracks, or polygons vary based on feature type. A feature can have at most one pose (it is an optional field).
    """

    political: typing.Optional[GeostorePoliticalProto] = None
    polygon: typing.Optional[typing.List[GeostorePolygonProto]] = None
    polygon_for_display: typing_extensions.Annotated[
        typing.Optional[GeostorePolygonProto],
        FieldMetadata(alias="polygonForDisplay"),
        pydantic.Field(
            alias="polygonForDisplay",
            description="Provide version of the geometry suitable for display. This has been subject to water removal and (possibly) moderate simplification.",
        ),
    ] = None
    """
    Provide version of the geometry suitable for display. This has been subject to water removal and (possibly) moderate simplification.
    """

    polyline: typing.Optional[typing.List[GeostorePolyLineProto]] = None
    pose: typing.Optional[GeostorePoseProto] = pydantic.Field(default=None)
    """
    Defines the geometry of a feature as a 6D pose, including lat, lng, altitude, roll, pitch, and yaw along the WGS-84 ellipsoid. Only the lat and lng are strictly required.
    """

    preferred_viewport: typing_extensions.Annotated[
        typing.Optional[GeostoreRectProto],
        FieldMetadata(alias="preferredViewport"),
        pydantic.Field(
            alias="preferredViewport",
            description='The preferred viewport for this feature. If present, this latitude-longitude rectangle holds the preferred viewport for the feature. For example, it might hold the bounds of the "central" portion of a large city. There are no aspect ratio requirements. This is an optional field: if no viewport is supplied, interested clients can use heuristics to determine a viewport. Calling the standard GetFeatureGeometryBound() function would be a good way to start but note that it can return an empty bounding box (e.g., if the feature has no geometry). The preferred viewport is not necessarily fully contained by the above bounding box.',
        ),
    ] = None
    """
    The preferred viewport for this feature. If present, this latitude-longitude rectangle holds the preferred viewport for the feature. For example, it might hold the bounds of the "central" portion of a large city. There are no aspect ratio requirements. This is an optional field: if no viewport is supplied, interested clients can use heuristics to determine a viewport. Calling the standard GetFeatureGeometryBound() function would be a good way to start but note that it can return an empty bounding box (e.g., if the feature has no geometry). The preferred viewport is not necessarily fully contained by the above bounding box.
    """

    property_value_status: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostorePropertyValueStatusProto]],
        FieldMetadata(alias="propertyValueStatus"),
        pydantic.Field(
            alias="propertyValueStatus",
            description="The value status of properties on this feature. For example, this specifies whether the feature is known to have no name (this is the value status of the 'FEATURE_NAME' property). Only property IDs which have no specific value are allowed to have a value status. Note: not all field types will be supported, please contact geo schema team if you want to enable this field for a field type that is not currently supported.",
        ),
    ] = None
    """
    The value status of properties on this feature. For example, this specifies whether the feature is known to have no name (this is the value status of the 'FEATURE_NAME' property). Only property IDs which have no specific value are allowed to have a value status. Note: not all field types will be supported, please contact geo schema team if you want to enable this field for a field type that is not currently supported.
    """

    rank: typing.Optional[float] = pydantic.Field(default=None)
    """
    WARNING: Please do NOT introduce new uses of this field; treat it as if it were deprecated. For appropriate ranking contacts, see g3doc/company/teams/gdeng/geo-schema-reference/home/feature-properties/rank.md. A floating-point number between 0.0 and 1.0 indicating how "important" we think this feature is. This can be used to decide which features to render on maps, and how to rank results when the user does a search. The rank can depend on any number of factors such as the number of references to this feature in web pages, geographic size, population, number of referring geographic entities, "priority" information encoded in the source data, etc.
    """

    rank_details: typing_extensions.Annotated[
        typing.Optional[GeostoreRankDetailsProto],
        FieldMetadata(alias="rankDetails"),
        pydantic.Field(
            alias="rankDetails",
            description="The rank field is computed as a weighted sum of several signals. This field contains a protocol buffer whose fields give those signals and their weights. Clients should try very hard not to depend on these individual signals and use the single rank field instead. At some point in the future, this field will not be exposed anymore.",
        ),
    ] = None
    """
    The rank field is computed as a weighted sum of several signals. This field contains a protocol buffer whose fields give those signals and their weights. Clients should try very hard not to depend on these individual signals and use the single rank field instead. At some point in the future, this field will not be exposed anymore.
    """

    raw_gconcept_instance_container: typing_extensions.Annotated[
        typing.Optional[GeostoreOntologyRawGConceptInstanceContainerProto],
        FieldMetadata(alias="rawGconceptInstanceContainer"),
        pydantic.Field(
            alias="rawGconceptInstanceContainer",
            description="Geo Ontology GConcept Instances - Design doc linked off http://go/geo-ontology - In order to shield clients from changes in GConcept representation we provide an accessor library: geostore/base/public/gconcept_instance.h",
        ),
    ] = None
    """
    Geo Ontology GConcept Instances - Design doc linked off http://go/geo-ontology - In order to shield clients from changes in GConcept representation we provide an accessor library: geostore/base/public/gconcept_instance.h
    """

    regulated_area: typing_extensions.Annotated[
        typing.Optional[GeostoreRegulatedAreaProto],
        FieldMetadata(alias="regulatedArea"),
        pydantic.Field(alias="regulatedArea"),
    ] = None
    related_border: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreFeatureIdProto]],
        FieldMetadata(alias="relatedBorder"),
        pydantic.Field(
            alias="relatedBorder",
            description="For TYPE_COUNTRY or TYPE_ADMINISTRATIVE_AREA1 features, this field defines the associated TYPE_BORDERs which reference this feature. The linked TYPE_BORDERs must have the feature.border set, pointing to this feature. TYPE_COUNTRY or TYPE_ADMINISTRATIVE_AREA1 features must have this field set for each TYPE_BORDER referencing them.",
        ),
    ] = None
    """
    For TYPE_COUNTRY or TYPE_ADMINISTRATIVE_AREA1 features, this field defines the associated TYPE_BORDERs which reference this feature. The linked TYPE_BORDERs must have the feature.border set, pointing to this feature. TYPE_COUNTRY or TYPE_ADMINISTRATIVE_AREA1 features must have this field set for each TYPE_BORDER referencing them.
    """

    related_entrance: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreEntranceReferenceProto]],
        FieldMetadata(alias="relatedEntrance"),
        pydantic.Field(
            alias="relatedEntrance",
            description="Logical relationship to other features that are entrances or exits to this feature.",
        ),
    ] = None
    """
    Logical relationship to other features that are entrances or exits to this feature.
    """

    related_feature: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreRelationProto]],
        FieldMetadata(alias="relatedFeature"),
        pydantic.Field(
            alias="relatedFeature",
            description='Geographic or logical relationships to other features. Importers don\'t need to fill a geographic relationship in - it is handled by related feature processing by a standalone pipeline. Adding "contained by" country relations is however encouraged (and required for TYPE_ROUTE features). WARNING: Updates to this field handled by standalone pipelines are NOT atomic with regard to updates to the features being referenced; we do not guarantee that a given MapFacts snapshot will be consistent between this field and the related features.',
        ),
    ] = None
    """
    Geographic or logical relationships to other features. Importers don't need to fill a geographic relationship in - it is handled by related feature processing by a standalone pipeline. Adding "contained by" country relations is however encouraged (and required for TYPE_ROUTE features). WARNING: Updates to this field handled by standalone pipelines are NOT atomic with regard to updates to the features being referenced; we do not guarantee that a given MapFacts snapshot will be consistent between this field and the related features.
    """

    related_terminal_point: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreFeatureIdProto]],
        FieldMetadata(alias="relatedTerminalPoint"),
        pydantic.Field(
            alias="relatedTerminalPoint",
            description="Terminal points associated with this feature. For instance, an airport terminal may have specifically designated pickup and drop-off points.",
        ),
    ] = None
    """
    Terminal points associated with this feature. For instance, an airport terminal may have specifically designated pickup and drop-off points.
    """

    related_timezone: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreTimezoneProto]],
        FieldMetadata(alias="relatedTimezone"),
        pydantic.Field(
            alias="relatedTimezone",
            description="Contains time zones known to be associated with a feature. Most features are associated with the single time zone that contains them. However, some larger features (countries, continents, etc.) are associated with all of the time zones they contain. Most features can have any number of related time zones, but TYPE_SEGMENT and TYPE_ESTABLISHMENT_POI features can have at most 1.",
        ),
    ] = None
    """
    Contains time zones known to be associated with a feature. Most features are associated with the single time zone that contains them. However, some larger features (countries, continents, etc.) are associated with all of the time zones they contain. Most features can have any number of related time zones, but TYPE_SEGMENT and TYPE_ESTABLISHMENT_POI features can have at most 1.
    """

    restriction_group: typing_extensions.Annotated[
        typing.Optional[GeostoreRestrictionGroupProto],
        FieldMetadata(alias="restrictionGroup"),
        pydantic.Field(alias="restrictionGroup"),
    ] = None
    road_monitor: typing_extensions.Annotated[
        typing.Optional[GeostoreRoadMonitorProto],
        FieldMetadata(alias="roadMonitor"),
        pydantic.Field(alias="roadMonitor"),
    ] = None
    route: typing.Optional[GeostoreRouteProto] = pydantic.Field(default=None)
    """
    Additional details on the feature types below can be found in the individual protocol buffer definitions. These extensions capture data that is specific to a set of feature types and which makes no sense for other feature types.
    """

    school_district: typing_extensions.Annotated[
        typing.Optional[GeostoreSchoolDistrictProto],
        FieldMetadata(alias="schoolDistrict"),
        pydantic.Field(alias="schoolDistrict"),
    ] = None
    segment: typing.Optional[GeostoreSegmentProto] = None
    segment_path: typing_extensions.Annotated[
        typing.Optional[GeostoreSegmentPathProto],
        FieldMetadata(alias="segmentPath"),
        pydantic.Field(alias="segmentPath"),
    ] = None
    sign: typing.Optional[GeostoreRoadSignProto] = None
    ski_boundary: typing_extensions.Annotated[
        typing.Optional[GeostoreSkiBoundaryProto],
        FieldMetadata(alias="skiBoundary"),
        pydantic.Field(alias="skiBoundary"),
    ] = None
    ski_lift: typing_extensions.Annotated[
        typing.Optional[GeostoreSkiLiftProto], FieldMetadata(alias="skiLift"), pydantic.Field(alias="skiLift")
    ] = None
    ski_trail: typing_extensions.Annotated[
        typing.Optional[GeostoreSkiTrailProto], FieldMetadata(alias="skiTrail"), pydantic.Field(alias="skiTrail")
    ] = None
    social_reference: typing_extensions.Annotated[
        typing.Optional[GeostoreSocialReferenceProto],
        FieldMetadata(alias="socialReference"),
        pydantic.Field(
            alias="socialReference",
            description="All establishments must have a social reference. WARNING: Aside from creating new establishments, please do NOT introduce new uses; treat social references as if they were deprecated. For alternatives and more, see g3doc/company/teams/gdeng/geo-schema-reference/home/feature-types/establishments/social-reference.md.",
        ),
    ] = None
    """
    All establishments must have a social reference. WARNING: Aside from creating new establishments, please do NOT introduce new uses; treat social references as if they were deprecated. For alternatives and more, see g3doc/company/teams/gdeng/geo-schema-reference/home/feature-types/establishments/social-reference.md.
    """

    source_info: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreSourceInfoProto]],
        FieldMetadata(alias="sourceInfo"),
        pydantic.Field(
            alias="sourceInfo",
            description='A list of the data sources that were used to construct this feature, together with optional "raw data" in the provider\'s format. Raw data should not be used by production clients but may be useful for exploring data that is not currently converted to a canonical form.',
        ),
    ] = None
    """
    A list of the data sources that were used to construct this feature, together with optional "raw data" in the provider's format. Raw data should not be used by production clients but may be useful for exploring data that is not currently converted to a canonical form.
    """

    status: typing.Optional[GeostoreExistenceProto] = pydantic.Field(default=None)
    """
    All features can have "existence" information associated with them.
    """

    storefront_geometry: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreAnchoredGeometryProto]],
        FieldMetadata(alias="storefrontGeometry"),
        pydantic.Field(
            alias="storefrontGeometry",
            description="Represents information about the store front geometry. Only TYPE_ESTABLISHMENT_POI should have this field set.",
        ),
    ] = None
    """
    Represents information about the store front geometry. Only TYPE_ESTABLISHMENT_POI should have this field set.
    """

    storefront_geometry_model: typing_extensions.Annotated[
        typing.Optional[GeostoreGeometryStoreReferenceProto],
        FieldMetadata(alias="storefrontGeometryModel"),
        pydantic.Field(
            alias="storefrontGeometryModel",
            description="Geometry Store ID and materialized geometry for a POI feature's storefront(s).",
        ),
    ] = None
    """
    Geometry Store ID and materialized geometry for a POI feature's storefront(s).
    """

    synthetic_geometry: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="syntheticGeometry"),
        pydantic.Field(
            alias="syntheticGeometry",
            description="We prefer features that have geometry over those that do not. In some cases we synthesize geometry (e.g., polygons for postal codes). This flag is set to indicate features that have such synthetic geometry.",
        ),
    ] = None
    """
    We prefer features that have geometry over those that do not. In some cases we synthesize geometry (e.g., polygons for postal codes). This flag is set to indicate features that have such synthetic geometry.
    """

    temporary_data: typing_extensions.Annotated[
        typing.Optional[Proto2BridgeMessageSet],
        FieldMetadata(alias="temporaryData"),
        pydantic.Field(
            alias="temporaryData",
            description="A place for clients to attach arbitrary data to a feature. Never set in MapFacts.",
        ),
    ] = None
    """
    A place for clients to attach arbitrary data to a feature. Never set in MapFacts.
    """

    three_dim_model: typing_extensions.Annotated[
        typing.Optional[GeostoreThreeDimensionalModelProto],
        FieldMetadata(alias="threeDimModel"),
        pydantic.Field(
            alias="threeDimModel",
            description="Captures full model representing the feature's 3D geometry. Should only be found on TYPE_COMPOUND_BUILDING features for now, but not part of the BuildingProto extension for possible future extensions.",
        ),
    ] = None
    """
    Captures full model representing the feature's 3D geometry. Should only be found on TYPE_COMPOUND_BUILDING features for now, but not part of the BuildingProto extension for possible future extensions.
    """

    toll_cluster: typing_extensions.Annotated[
        typing.Optional[GeostoreTollClusterProto],
        FieldMetadata(alias="tollCluster"),
        pydantic.Field(alias="tollCluster", description="Represents information about TYPE_TOLL_CLUSTER features."),
    ] = None
    """
    Represents information about TYPE_TOLL_CLUSTER features.
    """

    track: typing.Optional[typing.List[GeostoreTrackProto]] = pydantic.Field(default=None)
    """
    Defines the geometry of a feature as a sequence of 6D poses, including lat, lng, altitude, roll, pitch, and yaw. Only lat and lng are typically required. Each track has an index so that they can be viewed in a stable order.
    """

    transit_line: typing_extensions.Annotated[
        typing.Optional[GeostoreTransitLineProto],
        FieldMetadata(alias="transitLine"),
        pydantic.Field(alias="transitLine"),
    ] = None
    transit_line_variant: typing_extensions.Annotated[
        typing.Optional[GeostoreTransitLineVariantProto],
        FieldMetadata(alias="transitLineVariant"),
        pydantic.Field(alias="transitLineVariant", description="RESERVED"),
    ] = None
    """
    RESERVED
    """

    transit_station: typing_extensions.Annotated[
        typing.Optional[GeostoreTransitStationProto],
        FieldMetadata(alias="transitStation"),
        pydantic.Field(alias="transitStation"),
    ] = None
    type: typing.Optional[GeostoreFeatureProtoType] = pydantic.Field(default=None)
    """
    The type of this feature -- see comments above.
    """

    vertical_ordering: typing_extensions.Annotated[
        typing.Optional[GeostoreVerticalOrderingProto],
        FieldMetadata(alias="verticalOrdering"),
        pydantic.Field(
            alias="verticalOrdering",
            description="Represents vertical ordering for this feature relative to other geometrically-overlaping features. See go/aboutgrades for more information about distinction among different levels.",
        ),
    ] = None
    """
    Represents vertical ordering for this feature relative to other geometrically-overlaping features. See go/aboutgrades for more information about distinction among different levels.
    """

    visualization_area: typing_extensions.Annotated[
        typing.Optional[GeostoreGeometryStoreReferenceProto],
        FieldMetadata(alias="visualizationArea"),
        pydantic.Field(
            alias="visualizationArea",
            description="Geometry Store ID and materialized geometry representing a tight bounding box of the feature's geometry (or the building/grounds a POI occupies), e.g. for generating flyover experiences.",
        ),
    ] = None
    """
    Geometry Store ID and materialized geometry representing a tight bounding box of the feature's geometry (or the building/grounds a POI occupies), e.g. for generating flyover experiences.
    """

    water_removed_polygon: typing_extensions.Annotated[
        typing.Optional[GeostorePolygonProto],
        FieldMetadata(alias="waterRemovedPolygon"),
        pydantic.Field(
            alias="waterRemovedPolygon",
            description="A version of the geometry which has water removed but is not simplified (thus having equal or more vertices than polygon_for_display).",
        ),
    ] = None
    """
    A version of the geometry which has water removed but is not simplified (thus having equal or more vertices than polygon_for_display).
    """

    website: typing.Optional[typing.List[GeostoreUrlProto]] = pydantic.Field(default=None)
    """
    The official website of this feature. Stored as a repeated field to allow for multilingual official websites (see comments in url.proto).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .geostore_address_proto import GeostoreAddressProto
from .freebase_nested_struct import FreebaseNestedStruct
from .freebase_property_value import FreebasePropertyValue
from .freebase_topic import FreebaseTopic
from .freebase_value import FreebaseValue

update_forward_refs(
    GeostoreFeatureProto,
    FreebaseNestedStruct=FreebaseNestedStruct,
    FreebasePropertyValue=FreebasePropertyValue,
    FreebaseTopic=FreebaseTopic,
    FreebaseValue=FreebaseValue,
    GeostoreAddressProto=GeostoreAddressProto,
)
