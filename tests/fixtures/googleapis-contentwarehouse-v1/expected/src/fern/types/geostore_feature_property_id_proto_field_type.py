

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreFeaturePropertyIdProtoFieldType(enum.StrEnum):
    NONE = "NONE"
    ACCESS_POINT = "ACCESS_POINT"
    ADDRESS = "ADDRESS"
    ANCHORED_GEOMETRY_GEOMETRY_ID = "ANCHORED_GEOMETRY_GEOMETRY_ID"
    ASSOCIATED_EV_CHARGING_STATION = "ASSOCIATED_EV_CHARGING_STATION"
    ATTACHMENT = "ATTACHMENT"
    BIZBUILDER_REFERENCE = "BIZBUILDER_REFERENCE"
    BORDER_FEATURE_ID_LEFT = "BORDER_FEATURE_ID_LEFT"
    BORDER_FEATURE_ID_RIGHT = "BORDER_FEATURE_ID_RIGHT"
    BORDER_OVERRIDE_STATUS = "BORDER_OVERRIDE_STATUS"
    BORDER_STATUS = "BORDER_STATUS"
    BORDER_TYPE = "BORDER_TYPE"
    BORDER_LOGICAL_BORDER = "BORDER_LOGICAL_BORDER"
    BOUND = "BOUND"
    BUILDING_BASE_HEIGHT_METERS_AGL = "BUILDING_BASE_HEIGHT_METERS_AGL"
    BUILDING_DEFAULT_DISPLAY_LEVEL = "BUILDING_DEFAULT_DISPLAY_LEVEL"
    BUILDING_FLOORS = "BUILDING_FLOORS"
    BUILDING_HEIGHT_METERS = "BUILDING_HEIGHT_METERS"
    BUILDING_LEVEL = "BUILDING_LEVEL"
    BUILDING_STRUCTURE = "BUILDING_STRUCTURE"
    BUSINESS_CHAIN_CANONICAL_GCONCEPT = "BUSINESS_CHAIN_CANONICAL_GCONCEPT"
    BUSINESS_HOURS = "BUSINESS_HOURS"
    DATA_SOURCE = "DATA_SOURCE"
    DISPLAY_DATA = "DISPLAY_DATA"
    DISPUTED_AREA_ADMINISTERED_BY = "DISPUTED_AREA_ADMINISTERED_BY"
    DISPUTED_AREA_CLAIMANT = "DISPUTED_AREA_CLAIMANT"
    ENTRANCE_ALLOWANCE = "ENTRANCE_ALLOWANCE"
    ESTABLISHMENT_OPENING_HOURS_EXCEPTION = "ESTABLISHMENT_OPENING_HOURS_EXCEPTION"
    ESTABLISHMENT_OPENING_HOURS_REGULAR_HOURS = "ESTABLISHMENT_OPENING_HOURS_REGULAR_HOURS"
    ESTABLISHMENT_PRICE_INFO = "ESTABLISHMENT_PRICE_INFO"
    ESTABLISHMENT_SERVICE_AREA_SERVED_FEATURE = "ESTABLISHMENT_SERVICE_AREA_SERVED_FEATURE"
    EXISTENCE_STATUS = "EXISTENCE_STATUS"
    FEATURE_AVERAGE_ELEVATION = "FEATURE_AVERAGE_ELEVATION"
    FEATURE_BEST_LOCALE = "FEATURE_BEST_LOCALE"
    FEATURE_CELL_COVERING = "FEATURE_CELL_COVERING"
    FEATURE_CENTER = "FEATURE_CENTER"
    FEATURE_CHILD = "FEATURE_CHILD"
    FEATURE_EXEMPT_REGULATED_AREA = "FEATURE_EXEMPT_REGULATED_AREA"
    FEATURE_INTERIOR_CELL_COVERING = "FEATURE_INTERIOR_CELL_COVERING"
    FEATURE_NAME = "FEATURE_NAME"
    FEATURE_PARENT = "FEATURE_PARENT"
    FEATURE_POSE = "FEATURE_POSE"
    FEATURE_PREFERRED_VIEWPORT = "FEATURE_PREFERRED_VIEWPORT"
    FEATURE_TRACK = "FEATURE_TRACK"
    FEATURE_TYPE = "FEATURE_TYPE"
    FEATURE_WEBSITE = "FEATURE_WEBSITE"
    FIELD_RIGHTS = "FIELD_RIGHTS"
    FUTURE_GEOMETRY = "FUTURE_GEOMETRY"
    FUTURE_GEOMETRY_FOR = "FUTURE_GEOMETRY_FOR"
    GCONCEPT = "GCONCEPT"
    GEOMETRY3D = "GEOMETRY_3D"
    GEOMETRY_PRECISION_METERS = "GEOMETRY_PRECISION_METERS"
    GEOPOLITICAL_CONVEYS_ATTRIBUTION_TO = "GEOPOLITICAL_CONVEYS_ATTRIBUTION_TO"
    GEOPOLITICAL_REGION_SPECIFIC_NAME = "GEOPOLITICAL_REGION_SPECIFIC_NAME"
    GEOPOLITICAL_GEOMETRY_REST_OF_WORLD_POLYGON = "GEOPOLITICAL_GEOMETRY_REST_OF_WORLD_POLYGON"
    GEOPOLITICAL_GEOMETRY_SELF_POLYGON = "GEOPOLITICAL_GEOMETRY_SELF_POLYGON"
    INFERRED_GEOMETRY_GEOMETRY_COMPOSITION = "INFERRED_GEOMETRY_GEOMETRY_COMPOSITION"
    INFERRED_GEOMETRY_DEFINES_GEOMETRY_FOR = "INFERRED_GEOMETRY_DEFINES_GEOMETRY_FOR"
    INTERSECTION = "INTERSECTION"
    INTERSECTION_GROUP = "INTERSECTION_GROUP"
    INTERSECTION_GROUP_CHILD_GROUP = "INTERSECTION_GROUP_CHILD_GROUP"
    INTERSECTION_GROUP_GROUP_TYPE = "INTERSECTION_GROUP_GROUP_TYPE"
    INTERSECTION_GROUP_PARENT_GROUP = "INTERSECTION_GROUP_PARENT_GROUP"
    INTERSECTION_IN_GROUP = "INTERSECTION_IN_GROUP"
    INTERSECTION_TOLL_CLUSTER = "INTERSECTION_TOLL_CLUSTER"
    IN_SEGMENT = "IN_SEGMENT"
    KNOWLEDGE_GRAPH_PROPERTY = "KNOWLEDGE_GRAPH_PROPERTY"
    LABEL_BACKGROUND_COLOR = "LABEL_BACKGROUND_COLOR"
    LABEL_TEXT_COLOR = "LABEL_TEXT_COLOR"
    LANE_MARKER_BARRIER_MATERIALS = "LANE_MARKER_BARRIER_MATERIALS"
    LANE_MARKER_CROSSING_PATTERN = "LANE_MARKER_CROSSING_PATTERN"
    LANE_MARKER_LINEAR_PATTERN = "LANE_MARKER_LINEAR_PATTERN"
    LEVEL_BUILDING = "LEVEL_BUILDING"
    LEVEL_NUMBER = "LEVEL_NUMBER"
    LOCALE_LANGUAGE = "LOCALE_LANGUAGE"
    LOCALE_LOCALIZATION_POLICY_ID = "LOCALE_LOCALIZATION_POLICY_ID"
    LOGICAL_BORDER_BORDER_SEGMENT = "LOGICAL_BORDER_BORDER_SEGMENT"
    LOGICAL_BORDER_STATUS = "LOGICAL_BORDER_STATUS"
    OPERATIONS_TEMPORARY_CLOSURE = "OPERATIONS_TEMPORARY_CLOSURE"
    PARKING_ALLOWANCE = "PARKING_ALLOWANCE"
    PARKING_AVAILABLE = "PARKING_AVAILABLE"
    PARKING_OPENING_HOURS_EXCEPTION = "PARKING_OPENING_HOURS_EXCEPTION"
    PARKING_OPENING_HOURS_REGULAR_HOURS = "PARKING_OPENING_HOURS_REGULAR_HOURS"
    PARKING_PROVIDER_FEATURE = "PARKING_PROVIDER_FEATURE"
    PARKING_RESTRICTION = "PARKING_RESTRICTION"
    PEAK_PROMINENCE = "PEAK_PROMINENCE"
    PHONE_NUMBER = "PHONE_NUMBER"
    POINT = "POINT"
    POLITICAL_CLAIM = "POLITICAL_CLAIM"
    POLYGON = "POLYGON"
    POLYGON_FOR_DISPLAY = "POLYGON_FOR_DISPLAY"
    POLYLINE = "POLYLINE"
    RANK = "RANK"
    RANK_SIGNAL = "RANK_SIGNAL"
    REGULATED_AREA_RESTRICTION = "REGULATED_AREA_RESTRICTION"
    RELATED_BORDER = "RELATED_BORDER"
    RELATED_ENTRANCE = "RELATED_ENTRANCE"
    RELATED_FEATURE = "RELATED_FEATURE"
    RELATED_TERMINAL_POINT = "RELATED_TERMINAL_POINT"
    RELATED_TIMEZONE = "RELATED_TIMEZONE"
    RESTRICTION_GROUP_SEGMENT = "RESTRICTION_GROUP_SEGMENT"
    ROAD_MONITOR_MONITORED_ROAD = "ROAD_MONITOR_MONITORED_ROAD"
    ROUTE_CHILD_TYPE = "ROUTE_CHILD_TYPE"
    SCHOOL_DISTRICT_TYPE = "SCHOOL_DISTRICT_TYPE"
    SEGMENT_ADVISORY_MAXIMUM_SPEED = "SEGMENT_ADVISORY_MAXIMUM_SPEED"
    SEGMENT_AVERAGE_SPEED = "SEGMENT_AVERAGE_SPEED"
    SEGMENT_BARRIER = "SEGMENT_BARRIER"
    SEGMENT_BICYCLE_FACILITY = "SEGMENT_BICYCLE_FACILITY"
    SEGMENT_BICYCLE_SAFETY = "SEGMENT_BICYCLE_SAFETY"
    SEGMENT_CONDITION = "SEGMENT_CONDITION"
    SEGMENT_CONSTRUCTION_BEGIN_DATE = "SEGMENT_CONSTRUCTION_BEGIN_DATE"
    SEGMENT_CONSTRUCTION_END_DATE = "SEGMENT_CONSTRUCTION_END_DATE"
    SEGMENT_CONSTRUCTION_STATUS = "SEGMENT_CONSTRUCTION_STATUS"
    SEGMENT_COVERED = "SEGMENT_COVERED"
    SEGMENT_DISTANCE_TO_EDGE = "SEGMENT_DISTANCE_TO_EDGE"
    SEGMENT_EDGE_FOLLOWS_SEGMENT_BEGIN_FRACTION = "SEGMENT_EDGE_FOLLOWS_SEGMENT_BEGIN_FRACTION"
    SEGMENT_EDGE_FOLLOWS_SEGMENT_END_FRACTION = "SEGMENT_EDGE_FOLLOWS_SEGMENT_END_FRACTION"
    SEGMENT_ELEVATION = "SEGMENT_ELEVATION"
    SEGMENT_ENDPOINT = "SEGMENT_ENDPOINT"
    SEGMENT_GRADE_LEVEL_LIST = "SEGMENT_GRADE_LEVEL_LIST"
    SEGMENT_INTERNAL_DISALLOWED_CONNECTIONS = "SEGMENT_INTERNAL_DISALLOWED_CONNECTIONS"
    SEGMENT_INTERNAL_DISALLOWED_PRIMARY_CONNECTION = "SEGMENT_INTERNAL_DISALLOWED_PRIMARY_CONNECTION"
    SEGMENT_INTERNAL_TRAVEL_ALLOWANCE = "SEGMENT_INTERNAL_TRAVEL_ALLOWANCE"
    SEGMENT_INTERPOLATION_OFFSET_METERS = "SEGMENT_INTERPOLATION_OFFSET_METERS"
    SEGMENT_IS_MAX_PERMITTED_SPEED_DERIVED = "SEGMENT_IS_MAX_PERMITTED_SPEED_DERIVED"
    SEGMENT_LANE = "SEGMENT_LANE"
    SEGMENT_LEGAL_MAXIMUM_SPEED = "SEGMENT_LEGAL_MAXIMUM_SPEED"
    SEGMENT_LEGAL_MINIMUM_SPEED = "SEGMENT_LEGAL_MINIMUM_SPEED"
    SEGMENT_MAX_SPEED = "SEGMENT_MAX_SPEED"
    SEGMENT_ON_RIGHT = "SEGMENT_ON_RIGHT"
    SEGMENT_PATH = "SEGMENT_PATH"
    SEGMENT_PEDESTRIAN_CROSSING = "SEGMENT_PEDESTRIAN_CROSSING"
    SEGMENT_PEDESTRIAN_FACILITY = "SEGMENT_PEDESTRIAN_FACILITY"
    SEGMENT_PEDESTRIAN_GRADE = "SEGMENT_PEDESTRIAN_GRADE"
    SEGMENT_PRIORITY = "SEGMENT_PRIORITY"
    SEGMENT_RAMP_MAX_CONNECTED_PRIORITY = "SEGMENT_RAMP_MAX_CONNECTED_PRIORITY"
    SEGMENT_RESTRICTION = "SEGMENT_RESTRICTION"
    SEGMENT_ROAD_CAMERA = "SEGMENT_ROAD_CAMERA"
    SEGMENT_ROAD_SIGN = "SEGMENT_ROAD_SIGN"
    SEGMENT_ROUTE = "SEGMENT_ROUTE"
    SEGMENT_ROUTE_ASSOCIATION = "SEGMENT_ROUTE_ASSOCIATION"
    SEGMENT_SEPARATED_ROADWAYS = "SEGMENT_SEPARATED_ROADWAYS"
    SEGMENT_SLOPE = "SEGMENT_SLOPE"
    SEGMENT_SURFACE = "SEGMENT_SURFACE"
    SEGMENT_SWEEP = "SEGMENT_SWEEP"
    SEGMENT_TOLL_ROAD = "SEGMENT_TOLL_ROAD"
    SEGMENT_USAGE = "SEGMENT_USAGE"
    SEGMENT_VISIBLE_LANDMARK = "SEGMENT_VISIBLE_LANDMARK"
    SIGN_COMPONENT = "SIGN_COMPONENT"
    SOCIAL_REFERENCE_CLAIMED_GAIA_ID = "SOCIAL_REFERENCE_CLAIMED_GAIA_ID"
    SOURCE_INFO = "SOURCE_INFO"
    STATUS_CLOSED = "STATUS_CLOSED"
    STATUS_CLOSE_REASON = "STATUS_CLOSE_REASON"
    STATUS_END_AS_OF_DATE = "STATUS_END_AS_OF_DATE"
    STATUS_END_DATE = "STATUS_END_DATE"
    STATUS_REMOVED = "STATUS_REMOVED"
    STATUS_REMOVED_REASON = "STATUS_REMOVED_REASON"
    STATUS_START_DATE = "STATUS_START_DATE"
    STOREFRONT_GEOMETRY = "STOREFRONT_GEOMETRY"
    STOREFRONT_GEOMETRY_MODEL = "STOREFRONT_GEOMETRY_MODEL"
    SYNTHETIC_GEOMETRY = "SYNTHETIC_GEOMETRY"
    THREE_DIMENSIONAL_MODEL = "THREE_DIMENSIONAL_MODEL"
    TOLL_CLUSTER_INTERSECTION = "TOLL_CLUSTER_INTERSECTION"
    TRANSIT_LINE_AGENCY = "TRANSIT_LINE_AGENCY"
    TRANSIT_LINE_STATION = "TRANSIT_LINE_STATION"
    TRANSIT_LINE_VARIANT_LINE_CONCEPT = "TRANSIT_LINE_VARIANT_LINE_CONCEPT"
    TRANSIT_LINE_VARIANT_STOP = "TRANSIT_LINE_VARIANT_STOP"
    TRANSIT_LINE_VEHICLE_TYPE = "TRANSIT_LINE_VEHICLE_TYPE"
    TRANSIT_STATION_AGENCY_ASSOCIATION = "TRANSIT_STATION_AGENCY_ASSOCIATION"
    VERTICAL_ORDERING_LEVEL = "VERTICAL_ORDERING_LEVEL"
    VISUALIZATION_AREA = "VISUALIZATION_AREA"
    WATER_REMOVED_POLYGON = "WATER_REMOVED_POLYGON"
    DEPRECATED_DO_NOT_USE_EMAIL_ADDRESS = "DEPRECATED_DO_NOT_USE_EMAIL_ADDRESS"
    DEPRECATED_DO_NOT_USE_RANK_GEOMETRY = "DEPRECATED_DO_NOT_USE_RANK_GEOMETRY"
    DEPRECATED_DO_NOT_USE_SEGMENT_INFO = "DEPRECATED_DO_NOT_USE_SEGMENT_INFO"
    DEPRECATED_DO_NOT_USE_SEGMENT_LANE_LIST = "DEPRECATED_DO_NOT_USE_SEGMENT_LANE_LIST"
    DEPRECATED_DO_NOT_USE_SEGMENT_WRONG_WAY = "DEPRECATED_DO_NOT_USE_SEGMENT_WRONG_WAY"
    DEPRECATED_DO_NOT_USE_WEBSITE = "DEPRECATED_DO_NOT_USE_WEBSITE"
    FEATURE_ATTRIBUTE = "FEATURE_ATTRIBUTE"
    SOCIAL_REFERENCE = "SOCIAL_REFERENCE"
    CATEGORY = "CATEGORY"
    DEPRECATED_DO_NOT_USE_CAPITAL = "DEPRECATED_DO_NOT_USE_CAPITAL"
    DEPRECATED_DO_NOT_USE_DESCRIPTION = "DEPRECATED_DO_NOT_USE_DESCRIPTION"
    DEPRECATED_DO_NOT_USE_DISTINCT = "DEPRECATED_DO_NOT_USE_DISTINCT"
    DEPRECATED_DO_NOT_USE_DUPLICATE = "DEPRECATED_DO_NOT_USE_DUPLICATE"
    EDIT_PRECEDENCE = "EDIT_PRECEDENCE"
    DEPRECATED_DO_NOT_USE_EDIT_PRECEDENCE = "DEPRECATED_DO_NOT_USE_EDIT_PRECEDENCE"
    DEPRECATED_DO_NOT_USE_ENTRANCE_TARGET = "DEPRECATED_DO_NOT_USE_ENTRANCE_TARGET"
    DEPRECATED_DO_NOT_USE_ESTABLISHMENT_PLACE_ACTION_PAGE = "DEPRECATED_DO_NOT_USE_ESTABLISHMENT_PLACE_ACTION_PAGE"
    DEPRECATED_DO_NOT_USE_ESTABLISHMENT_TYPE = "DEPRECATED_DO_NOT_USE_ESTABLISHMENT_TYPE"
    DEPRECATED_DO_NOT_USE_EVENT = "DEPRECATED_DO_NOT_USE_EVENT"
    DEPRECATED_DO_NOT_USE_GEOMETRIC_ACCURACY = "DEPRECATED_DO_NOT_USE_GEOMETRIC_ACCURACY"
    DEPRECATED_DO_NOT_USE_HIGHEST_GRADE = "DEPRECATED_DO_NOT_USE_HIGHEST_GRADE"
    DEPRECATED_DO_NOT_USE_ID_TO_OVERRIDE = "DEPRECATED_DO_NOT_USE_ID_TO_OVERRIDE"
    DEPRECATED_DO_NOT_USE_ISSUE_HISTORY = "DEPRECATED_DO_NOT_USE_ISSUE_HISTORY"
    DEPRECATED_DO_NOT_USE_ISSUE_METADATA = "DEPRECATED_DO_NOT_USE_ISSUE_METADATA"
    DEPRECATED_DO_NOT_USE_KNOWLEDGE_GRAPH_ID = "DEPRECATED_DO_NOT_USE_KNOWLEDGE_GRAPH_ID"
    DEPRECATED_DO_NOT_USE_LOWEST_GRADE = "DEPRECATED_DO_NOT_USE_LOWEST_GRADE"
    DEPRECATED_DO_NOT_USE_PAYMENT_TYPES = "DEPRECATED_DO_NOT_USE_PAYMENT_TYPES"
    DEPRECATED_DO_NOT_USE_PHOTO = "DEPRECATED_DO_NOT_USE_PHOTO"
    DEPRECATED_DO_NOT_USE_PHOTO_URL = "DEPRECATED_DO_NOT_USE_PHOTO_URL"
    DEPRECATED_DO_NOT_USE_PLACE_CLOSED = "DEPRECATED_DO_NOT_USE_PLACE_CLOSED"
    DEPRECATED_DO_NOT_USE_POPULATION = "DEPRECATED_DO_NOT_USE_POPULATION"
    DEPRECATED_DO_NOT_USE_RANK_USER = "DEPRECATED_DO_NOT_USE_RANK_USER"
    DEPRECATED_DO_NOT_USE_REMOVE_DUPLICATE = "DEPRECATED_DO_NOT_USE_REMOVE_DUPLICATE"
    DEPRECATED_DO_NOT_USE_REMOVE_PLACE = "DEPRECATED_DO_NOT_USE_REMOVE_PLACE"
    DEPRECATED_DO_NOT_USE_SCHOOL_TYPE = "DEPRECATED_DO_NOT_USE_SCHOOL_TYPE"
    DEPRECATED_DO_NOT_USE_SEGMENT_ELEVATION_BEGIN = "DEPRECATED_DO_NOT_USE_SEGMENT_ELEVATION_BEGIN"
    DEPRECATED_DO_NOT_USE_SEGMENT_ELEVATION_END = "DEPRECATED_DO_NOT_USE_SEGMENT_ELEVATION_END"
    DEPRECATED_DO_NOT_USE_SEGMENT_ELEVATION_MIDDLE = "DEPRECATED_DO_NOT_USE_SEGMENT_ELEVATION_MIDDLE"
    DEPRECATED_DO_NOT_USE_SYLLABUS = "DEPRECATED_DO_NOT_USE_SYLLABUS"
    DEPRECATED_DO_NOT_USE_TRACK_CLASS = "DEPRECATED_DO_NOT_USE_TRACK_CLASS"
    DEPRECATED_DO_NOT_USE_VIEWCODE_INFO = "DEPRECATED_DO_NOT_USE_VIEWCODE_INFO"
    DEPRECATED_DO_NOT_USE_WORKAREA = "DEPRECATED_DO_NOT_USE_WORKAREA"
    DEPRECATED_DO_NOT_USE_INFERRED_GEOMETRY_INCLUDES_GEOMETRY_OF = (
        "DEPRECATED_DO_NOT_USE_INFERRED_GEOMETRY_INCLUDES_GEOMETRY_OF"
    )
    DEPRECATED_DO_NOT_USE_INFERRED_GEOMETRY_EXCLUDES_GEOMETRY_OF = (
        "DEPRECATED_DO_NOT_USE_INFERRED_GEOMETRY_EXCLUDES_GEOMETRY_OF"
    )
    DEPRECATED_DO_NOT_USE_TRANSIT_STATION_AGENCY = "DEPRECATED_DO_NOT_USE_TRANSIT_STATION_AGENCY"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        access_point: typing.Callable[[], T_Result],
        address: typing.Callable[[], T_Result],
        anchored_geometry_geometry_id: typing.Callable[[], T_Result],
        associated_ev_charging_station: typing.Callable[[], T_Result],
        attachment: typing.Callable[[], T_Result],
        bizbuilder_reference: typing.Callable[[], T_Result],
        border_feature_id_left: typing.Callable[[], T_Result],
        border_feature_id_right: typing.Callable[[], T_Result],
        border_override_status: typing.Callable[[], T_Result],
        border_status: typing.Callable[[], T_Result],
        border_type: typing.Callable[[], T_Result],
        border_logical_border: typing.Callable[[], T_Result],
        bound: typing.Callable[[], T_Result],
        building_base_height_meters_agl: typing.Callable[[], T_Result],
        building_default_display_level: typing.Callable[[], T_Result],
        building_floors: typing.Callable[[], T_Result],
        building_height_meters: typing.Callable[[], T_Result],
        building_level: typing.Callable[[], T_Result],
        building_structure: typing.Callable[[], T_Result],
        business_chain_canonical_gconcept: typing.Callable[[], T_Result],
        business_hours: typing.Callable[[], T_Result],
        data_source: typing.Callable[[], T_Result],
        display_data: typing.Callable[[], T_Result],
        disputed_area_administered_by: typing.Callable[[], T_Result],
        disputed_area_claimant: typing.Callable[[], T_Result],
        entrance_allowance: typing.Callable[[], T_Result],
        establishment_opening_hours_exception: typing.Callable[[], T_Result],
        establishment_opening_hours_regular_hours: typing.Callable[[], T_Result],
        establishment_price_info: typing.Callable[[], T_Result],
        establishment_service_area_served_feature: typing.Callable[[], T_Result],
        existence_status: typing.Callable[[], T_Result],
        feature_average_elevation: typing.Callable[[], T_Result],
        feature_best_locale: typing.Callable[[], T_Result],
        feature_cell_covering: typing.Callable[[], T_Result],
        feature_center: typing.Callable[[], T_Result],
        feature_child: typing.Callable[[], T_Result],
        feature_exempt_regulated_area: typing.Callable[[], T_Result],
        feature_interior_cell_covering: typing.Callable[[], T_Result],
        feature_name: typing.Callable[[], T_Result],
        feature_parent: typing.Callable[[], T_Result],
        feature_pose: typing.Callable[[], T_Result],
        feature_preferred_viewport: typing.Callable[[], T_Result],
        feature_track: typing.Callable[[], T_Result],
        feature_type: typing.Callable[[], T_Result],
        feature_website: typing.Callable[[], T_Result],
        field_rights: typing.Callable[[], T_Result],
        future_geometry: typing.Callable[[], T_Result],
        future_geometry_for: typing.Callable[[], T_Result],
        gconcept: typing.Callable[[], T_Result],
        geometry3d: typing.Callable[[], T_Result],
        geometry_precision_meters: typing.Callable[[], T_Result],
        geopolitical_conveys_attribution_to: typing.Callable[[], T_Result],
        geopolitical_region_specific_name: typing.Callable[[], T_Result],
        geopolitical_geometry_rest_of_world_polygon: typing.Callable[[], T_Result],
        geopolitical_geometry_self_polygon: typing.Callable[[], T_Result],
        inferred_geometry_geometry_composition: typing.Callable[[], T_Result],
        inferred_geometry_defines_geometry_for: typing.Callable[[], T_Result],
        intersection: typing.Callable[[], T_Result],
        intersection_group: typing.Callable[[], T_Result],
        intersection_group_child_group: typing.Callable[[], T_Result],
        intersection_group_group_type: typing.Callable[[], T_Result],
        intersection_group_parent_group: typing.Callable[[], T_Result],
        intersection_in_group: typing.Callable[[], T_Result],
        intersection_toll_cluster: typing.Callable[[], T_Result],
        in_segment: typing.Callable[[], T_Result],
        knowledge_graph_property: typing.Callable[[], T_Result],
        label_background_color: typing.Callable[[], T_Result],
        label_text_color: typing.Callable[[], T_Result],
        lane_marker_barrier_materials: typing.Callable[[], T_Result],
        lane_marker_crossing_pattern: typing.Callable[[], T_Result],
        lane_marker_linear_pattern: typing.Callable[[], T_Result],
        level_building: typing.Callable[[], T_Result],
        level_number: typing.Callable[[], T_Result],
        locale_language: typing.Callable[[], T_Result],
        locale_localization_policy_id: typing.Callable[[], T_Result],
        logical_border_border_segment: typing.Callable[[], T_Result],
        logical_border_status: typing.Callable[[], T_Result],
        operations_temporary_closure: typing.Callable[[], T_Result],
        parking_allowance: typing.Callable[[], T_Result],
        parking_available: typing.Callable[[], T_Result],
        parking_opening_hours_exception: typing.Callable[[], T_Result],
        parking_opening_hours_regular_hours: typing.Callable[[], T_Result],
        parking_provider_feature: typing.Callable[[], T_Result],
        parking_restriction: typing.Callable[[], T_Result],
        peak_prominence: typing.Callable[[], T_Result],
        phone_number: typing.Callable[[], T_Result],
        point: typing.Callable[[], T_Result],
        political_claim: typing.Callable[[], T_Result],
        polygon: typing.Callable[[], T_Result],
        polygon_for_display: typing.Callable[[], T_Result],
        polyline: typing.Callable[[], T_Result],
        rank: typing.Callable[[], T_Result],
        rank_signal: typing.Callable[[], T_Result],
        regulated_area_restriction: typing.Callable[[], T_Result],
        related_border: typing.Callable[[], T_Result],
        related_entrance: typing.Callable[[], T_Result],
        related_feature: typing.Callable[[], T_Result],
        related_terminal_point: typing.Callable[[], T_Result],
        related_timezone: typing.Callable[[], T_Result],
        restriction_group_segment: typing.Callable[[], T_Result],
        road_monitor_monitored_road: typing.Callable[[], T_Result],
        route_child_type: typing.Callable[[], T_Result],
        school_district_type: typing.Callable[[], T_Result],
        segment_advisory_maximum_speed: typing.Callable[[], T_Result],
        segment_average_speed: typing.Callable[[], T_Result],
        segment_barrier: typing.Callable[[], T_Result],
        segment_bicycle_facility: typing.Callable[[], T_Result],
        segment_bicycle_safety: typing.Callable[[], T_Result],
        segment_condition: typing.Callable[[], T_Result],
        segment_construction_begin_date: typing.Callable[[], T_Result],
        segment_construction_end_date: typing.Callable[[], T_Result],
        segment_construction_status: typing.Callable[[], T_Result],
        segment_covered: typing.Callable[[], T_Result],
        segment_distance_to_edge: typing.Callable[[], T_Result],
        segment_edge_follows_segment_begin_fraction: typing.Callable[[], T_Result],
        segment_edge_follows_segment_end_fraction: typing.Callable[[], T_Result],
        segment_elevation: typing.Callable[[], T_Result],
        segment_endpoint: typing.Callable[[], T_Result],
        segment_grade_level_list: typing.Callable[[], T_Result],
        segment_internal_disallowed_connections: typing.Callable[[], T_Result],
        segment_internal_disallowed_primary_connection: typing.Callable[[], T_Result],
        segment_internal_travel_allowance: typing.Callable[[], T_Result],
        segment_interpolation_offset_meters: typing.Callable[[], T_Result],
        segment_is_max_permitted_speed_derived: typing.Callable[[], T_Result],
        segment_lane: typing.Callable[[], T_Result],
        segment_legal_maximum_speed: typing.Callable[[], T_Result],
        segment_legal_minimum_speed: typing.Callable[[], T_Result],
        segment_max_speed: typing.Callable[[], T_Result],
        segment_on_right: typing.Callable[[], T_Result],
        segment_path: typing.Callable[[], T_Result],
        segment_pedestrian_crossing: typing.Callable[[], T_Result],
        segment_pedestrian_facility: typing.Callable[[], T_Result],
        segment_pedestrian_grade: typing.Callable[[], T_Result],
        segment_priority: typing.Callable[[], T_Result],
        segment_ramp_max_connected_priority: typing.Callable[[], T_Result],
        segment_restriction: typing.Callable[[], T_Result],
        segment_road_camera: typing.Callable[[], T_Result],
        segment_road_sign: typing.Callable[[], T_Result],
        segment_route: typing.Callable[[], T_Result],
        segment_route_association: typing.Callable[[], T_Result],
        segment_separated_roadways: typing.Callable[[], T_Result],
        segment_slope: typing.Callable[[], T_Result],
        segment_surface: typing.Callable[[], T_Result],
        segment_sweep: typing.Callable[[], T_Result],
        segment_toll_road: typing.Callable[[], T_Result],
        segment_usage: typing.Callable[[], T_Result],
        segment_visible_landmark: typing.Callable[[], T_Result],
        sign_component: typing.Callable[[], T_Result],
        social_reference_claimed_gaia_id: typing.Callable[[], T_Result],
        source_info: typing.Callable[[], T_Result],
        status_closed: typing.Callable[[], T_Result],
        status_close_reason: typing.Callable[[], T_Result],
        status_end_as_of_date: typing.Callable[[], T_Result],
        status_end_date: typing.Callable[[], T_Result],
        status_removed: typing.Callable[[], T_Result],
        status_removed_reason: typing.Callable[[], T_Result],
        status_start_date: typing.Callable[[], T_Result],
        storefront_geometry: typing.Callable[[], T_Result],
        storefront_geometry_model: typing.Callable[[], T_Result],
        synthetic_geometry: typing.Callable[[], T_Result],
        three_dimensional_model: typing.Callable[[], T_Result],
        toll_cluster_intersection: typing.Callable[[], T_Result],
        transit_line_agency: typing.Callable[[], T_Result],
        transit_line_station: typing.Callable[[], T_Result],
        transit_line_variant_line_concept: typing.Callable[[], T_Result],
        transit_line_variant_stop: typing.Callable[[], T_Result],
        transit_line_vehicle_type: typing.Callable[[], T_Result],
        transit_station_agency_association: typing.Callable[[], T_Result],
        vertical_ordering_level: typing.Callable[[], T_Result],
        visualization_area: typing.Callable[[], T_Result],
        water_removed_polygon: typing.Callable[[], T_Result],
        deprecated_do_not_use_email_address: typing.Callable[[], T_Result],
        deprecated_do_not_use_rank_geometry: typing.Callable[[], T_Result],
        deprecated_do_not_use_segment_info: typing.Callable[[], T_Result],
        deprecated_do_not_use_segment_lane_list: typing.Callable[[], T_Result],
        deprecated_do_not_use_segment_wrong_way: typing.Callable[[], T_Result],
        deprecated_do_not_use_website: typing.Callable[[], T_Result],
        feature_attribute: typing.Callable[[], T_Result],
        social_reference: typing.Callable[[], T_Result],
        category: typing.Callable[[], T_Result],
        deprecated_do_not_use_capital: typing.Callable[[], T_Result],
        deprecated_do_not_use_description: typing.Callable[[], T_Result],
        deprecated_do_not_use_distinct: typing.Callable[[], T_Result],
        deprecated_do_not_use_duplicate: typing.Callable[[], T_Result],
        edit_precedence: typing.Callable[[], T_Result],
        deprecated_do_not_use_edit_precedence: typing.Callable[[], T_Result],
        deprecated_do_not_use_entrance_target: typing.Callable[[], T_Result],
        deprecated_do_not_use_establishment_place_action_page: typing.Callable[[], T_Result],
        deprecated_do_not_use_establishment_type: typing.Callable[[], T_Result],
        deprecated_do_not_use_event: typing.Callable[[], T_Result],
        deprecated_do_not_use_geometric_accuracy: typing.Callable[[], T_Result],
        deprecated_do_not_use_highest_grade: typing.Callable[[], T_Result],
        deprecated_do_not_use_id_to_override: typing.Callable[[], T_Result],
        deprecated_do_not_use_issue_history: typing.Callable[[], T_Result],
        deprecated_do_not_use_issue_metadata: typing.Callable[[], T_Result],
        deprecated_do_not_use_knowledge_graph_id: typing.Callable[[], T_Result],
        deprecated_do_not_use_lowest_grade: typing.Callable[[], T_Result],
        deprecated_do_not_use_payment_types: typing.Callable[[], T_Result],
        deprecated_do_not_use_photo: typing.Callable[[], T_Result],
        deprecated_do_not_use_photo_url: typing.Callable[[], T_Result],
        deprecated_do_not_use_place_closed: typing.Callable[[], T_Result],
        deprecated_do_not_use_population: typing.Callable[[], T_Result],
        deprecated_do_not_use_rank_user: typing.Callable[[], T_Result],
        deprecated_do_not_use_remove_duplicate: typing.Callable[[], T_Result],
        deprecated_do_not_use_remove_place: typing.Callable[[], T_Result],
        deprecated_do_not_use_school_type: typing.Callable[[], T_Result],
        deprecated_do_not_use_segment_elevation_begin: typing.Callable[[], T_Result],
        deprecated_do_not_use_segment_elevation_end: typing.Callable[[], T_Result],
        deprecated_do_not_use_segment_elevation_middle: typing.Callable[[], T_Result],
        deprecated_do_not_use_syllabus: typing.Callable[[], T_Result],
        deprecated_do_not_use_track_class: typing.Callable[[], T_Result],
        deprecated_do_not_use_viewcode_info: typing.Callable[[], T_Result],
        deprecated_do_not_use_workarea: typing.Callable[[], T_Result],
        deprecated_do_not_use_inferred_geometry_includes_geometry_of: typing.Callable[[], T_Result],
        deprecated_do_not_use_inferred_geometry_excludes_geometry_of: typing.Callable[[], T_Result],
        deprecated_do_not_use_transit_station_agency: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreFeaturePropertyIdProtoFieldType.NONE:
            return none()
        if self is GeostoreFeaturePropertyIdProtoFieldType.ACCESS_POINT:
            return access_point()
        if self is GeostoreFeaturePropertyIdProtoFieldType.ADDRESS:
            return address()
        if self is GeostoreFeaturePropertyIdProtoFieldType.ANCHORED_GEOMETRY_GEOMETRY_ID:
            return anchored_geometry_geometry_id()
        if self is GeostoreFeaturePropertyIdProtoFieldType.ASSOCIATED_EV_CHARGING_STATION:
            return associated_ev_charging_station()
        if self is GeostoreFeaturePropertyIdProtoFieldType.ATTACHMENT:
            return attachment()
        if self is GeostoreFeaturePropertyIdProtoFieldType.BIZBUILDER_REFERENCE:
            return bizbuilder_reference()
        if self is GeostoreFeaturePropertyIdProtoFieldType.BORDER_FEATURE_ID_LEFT:
            return border_feature_id_left()
        if self is GeostoreFeaturePropertyIdProtoFieldType.BORDER_FEATURE_ID_RIGHT:
            return border_feature_id_right()
        if self is GeostoreFeaturePropertyIdProtoFieldType.BORDER_OVERRIDE_STATUS:
            return border_override_status()
        if self is GeostoreFeaturePropertyIdProtoFieldType.BORDER_STATUS:
            return border_status()
        if self is GeostoreFeaturePropertyIdProtoFieldType.BORDER_TYPE:
            return border_type()
        if self is GeostoreFeaturePropertyIdProtoFieldType.BORDER_LOGICAL_BORDER:
            return border_logical_border()
        if self is GeostoreFeaturePropertyIdProtoFieldType.BOUND:
            return bound()
        if self is GeostoreFeaturePropertyIdProtoFieldType.BUILDING_BASE_HEIGHT_METERS_AGL:
            return building_base_height_meters_agl()
        if self is GeostoreFeaturePropertyIdProtoFieldType.BUILDING_DEFAULT_DISPLAY_LEVEL:
            return building_default_display_level()
        if self is GeostoreFeaturePropertyIdProtoFieldType.BUILDING_FLOORS:
            return building_floors()
        if self is GeostoreFeaturePropertyIdProtoFieldType.BUILDING_HEIGHT_METERS:
            return building_height_meters()
        if self is GeostoreFeaturePropertyIdProtoFieldType.BUILDING_LEVEL:
            return building_level()
        if self is GeostoreFeaturePropertyIdProtoFieldType.BUILDING_STRUCTURE:
            return building_structure()
        if self is GeostoreFeaturePropertyIdProtoFieldType.BUSINESS_CHAIN_CANONICAL_GCONCEPT:
            return business_chain_canonical_gconcept()
        if self is GeostoreFeaturePropertyIdProtoFieldType.BUSINESS_HOURS:
            return business_hours()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DATA_SOURCE:
            return data_source()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DISPLAY_DATA:
            return display_data()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DISPUTED_AREA_ADMINISTERED_BY:
            return disputed_area_administered_by()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DISPUTED_AREA_CLAIMANT:
            return disputed_area_claimant()
        if self is GeostoreFeaturePropertyIdProtoFieldType.ENTRANCE_ALLOWANCE:
            return entrance_allowance()
        if self is GeostoreFeaturePropertyIdProtoFieldType.ESTABLISHMENT_OPENING_HOURS_EXCEPTION:
            return establishment_opening_hours_exception()
        if self is GeostoreFeaturePropertyIdProtoFieldType.ESTABLISHMENT_OPENING_HOURS_REGULAR_HOURS:
            return establishment_opening_hours_regular_hours()
        if self is GeostoreFeaturePropertyIdProtoFieldType.ESTABLISHMENT_PRICE_INFO:
            return establishment_price_info()
        if self is GeostoreFeaturePropertyIdProtoFieldType.ESTABLISHMENT_SERVICE_AREA_SERVED_FEATURE:
            return establishment_service_area_served_feature()
        if self is GeostoreFeaturePropertyIdProtoFieldType.EXISTENCE_STATUS:
            return existence_status()
        if self is GeostoreFeaturePropertyIdProtoFieldType.FEATURE_AVERAGE_ELEVATION:
            return feature_average_elevation()
        if self is GeostoreFeaturePropertyIdProtoFieldType.FEATURE_BEST_LOCALE:
            return feature_best_locale()
        if self is GeostoreFeaturePropertyIdProtoFieldType.FEATURE_CELL_COVERING:
            return feature_cell_covering()
        if self is GeostoreFeaturePropertyIdProtoFieldType.FEATURE_CENTER:
            return feature_center()
        if self is GeostoreFeaturePropertyIdProtoFieldType.FEATURE_CHILD:
            return feature_child()
        if self is GeostoreFeaturePropertyIdProtoFieldType.FEATURE_EXEMPT_REGULATED_AREA:
            return feature_exempt_regulated_area()
        if self is GeostoreFeaturePropertyIdProtoFieldType.FEATURE_INTERIOR_CELL_COVERING:
            return feature_interior_cell_covering()
        if self is GeostoreFeaturePropertyIdProtoFieldType.FEATURE_NAME:
            return feature_name()
        if self is GeostoreFeaturePropertyIdProtoFieldType.FEATURE_PARENT:
            return feature_parent()
        if self is GeostoreFeaturePropertyIdProtoFieldType.FEATURE_POSE:
            return feature_pose()
        if self is GeostoreFeaturePropertyIdProtoFieldType.FEATURE_PREFERRED_VIEWPORT:
            return feature_preferred_viewport()
        if self is GeostoreFeaturePropertyIdProtoFieldType.FEATURE_TRACK:
            return feature_track()
        if self is GeostoreFeaturePropertyIdProtoFieldType.FEATURE_TYPE:
            return feature_type()
        if self is GeostoreFeaturePropertyIdProtoFieldType.FEATURE_WEBSITE:
            return feature_website()
        if self is GeostoreFeaturePropertyIdProtoFieldType.FIELD_RIGHTS:
            return field_rights()
        if self is GeostoreFeaturePropertyIdProtoFieldType.FUTURE_GEOMETRY:
            return future_geometry()
        if self is GeostoreFeaturePropertyIdProtoFieldType.FUTURE_GEOMETRY_FOR:
            return future_geometry_for()
        if self is GeostoreFeaturePropertyIdProtoFieldType.GCONCEPT:
            return gconcept()
        if self is GeostoreFeaturePropertyIdProtoFieldType.GEOMETRY3D:
            return geometry3d()
        if self is GeostoreFeaturePropertyIdProtoFieldType.GEOMETRY_PRECISION_METERS:
            return geometry_precision_meters()
        if self is GeostoreFeaturePropertyIdProtoFieldType.GEOPOLITICAL_CONVEYS_ATTRIBUTION_TO:
            return geopolitical_conveys_attribution_to()
        if self is GeostoreFeaturePropertyIdProtoFieldType.GEOPOLITICAL_REGION_SPECIFIC_NAME:
            return geopolitical_region_specific_name()
        if self is GeostoreFeaturePropertyIdProtoFieldType.GEOPOLITICAL_GEOMETRY_REST_OF_WORLD_POLYGON:
            return geopolitical_geometry_rest_of_world_polygon()
        if self is GeostoreFeaturePropertyIdProtoFieldType.GEOPOLITICAL_GEOMETRY_SELF_POLYGON:
            return geopolitical_geometry_self_polygon()
        if self is GeostoreFeaturePropertyIdProtoFieldType.INFERRED_GEOMETRY_GEOMETRY_COMPOSITION:
            return inferred_geometry_geometry_composition()
        if self is GeostoreFeaturePropertyIdProtoFieldType.INFERRED_GEOMETRY_DEFINES_GEOMETRY_FOR:
            return inferred_geometry_defines_geometry_for()
        if self is GeostoreFeaturePropertyIdProtoFieldType.INTERSECTION:
            return intersection()
        if self is GeostoreFeaturePropertyIdProtoFieldType.INTERSECTION_GROUP:
            return intersection_group()
        if self is GeostoreFeaturePropertyIdProtoFieldType.INTERSECTION_GROUP_CHILD_GROUP:
            return intersection_group_child_group()
        if self is GeostoreFeaturePropertyIdProtoFieldType.INTERSECTION_GROUP_GROUP_TYPE:
            return intersection_group_group_type()
        if self is GeostoreFeaturePropertyIdProtoFieldType.INTERSECTION_GROUP_PARENT_GROUP:
            return intersection_group_parent_group()
        if self is GeostoreFeaturePropertyIdProtoFieldType.INTERSECTION_IN_GROUP:
            return intersection_in_group()
        if self is GeostoreFeaturePropertyIdProtoFieldType.INTERSECTION_TOLL_CLUSTER:
            return intersection_toll_cluster()
        if self is GeostoreFeaturePropertyIdProtoFieldType.IN_SEGMENT:
            return in_segment()
        if self is GeostoreFeaturePropertyIdProtoFieldType.KNOWLEDGE_GRAPH_PROPERTY:
            return knowledge_graph_property()
        if self is GeostoreFeaturePropertyIdProtoFieldType.LABEL_BACKGROUND_COLOR:
            return label_background_color()
        if self is GeostoreFeaturePropertyIdProtoFieldType.LABEL_TEXT_COLOR:
            return label_text_color()
        if self is GeostoreFeaturePropertyIdProtoFieldType.LANE_MARKER_BARRIER_MATERIALS:
            return lane_marker_barrier_materials()
        if self is GeostoreFeaturePropertyIdProtoFieldType.LANE_MARKER_CROSSING_PATTERN:
            return lane_marker_crossing_pattern()
        if self is GeostoreFeaturePropertyIdProtoFieldType.LANE_MARKER_LINEAR_PATTERN:
            return lane_marker_linear_pattern()
        if self is GeostoreFeaturePropertyIdProtoFieldType.LEVEL_BUILDING:
            return level_building()
        if self is GeostoreFeaturePropertyIdProtoFieldType.LEVEL_NUMBER:
            return level_number()
        if self is GeostoreFeaturePropertyIdProtoFieldType.LOCALE_LANGUAGE:
            return locale_language()
        if self is GeostoreFeaturePropertyIdProtoFieldType.LOCALE_LOCALIZATION_POLICY_ID:
            return locale_localization_policy_id()
        if self is GeostoreFeaturePropertyIdProtoFieldType.LOGICAL_BORDER_BORDER_SEGMENT:
            return logical_border_border_segment()
        if self is GeostoreFeaturePropertyIdProtoFieldType.LOGICAL_BORDER_STATUS:
            return logical_border_status()
        if self is GeostoreFeaturePropertyIdProtoFieldType.OPERATIONS_TEMPORARY_CLOSURE:
            return operations_temporary_closure()
        if self is GeostoreFeaturePropertyIdProtoFieldType.PARKING_ALLOWANCE:
            return parking_allowance()
        if self is GeostoreFeaturePropertyIdProtoFieldType.PARKING_AVAILABLE:
            return parking_available()
        if self is GeostoreFeaturePropertyIdProtoFieldType.PARKING_OPENING_HOURS_EXCEPTION:
            return parking_opening_hours_exception()
        if self is GeostoreFeaturePropertyIdProtoFieldType.PARKING_OPENING_HOURS_REGULAR_HOURS:
            return parking_opening_hours_regular_hours()
        if self is GeostoreFeaturePropertyIdProtoFieldType.PARKING_PROVIDER_FEATURE:
            return parking_provider_feature()
        if self is GeostoreFeaturePropertyIdProtoFieldType.PARKING_RESTRICTION:
            return parking_restriction()
        if self is GeostoreFeaturePropertyIdProtoFieldType.PEAK_PROMINENCE:
            return peak_prominence()
        if self is GeostoreFeaturePropertyIdProtoFieldType.PHONE_NUMBER:
            return phone_number()
        if self is GeostoreFeaturePropertyIdProtoFieldType.POINT:
            return point()
        if self is GeostoreFeaturePropertyIdProtoFieldType.POLITICAL_CLAIM:
            return political_claim()
        if self is GeostoreFeaturePropertyIdProtoFieldType.POLYGON:
            return polygon()
        if self is GeostoreFeaturePropertyIdProtoFieldType.POLYGON_FOR_DISPLAY:
            return polygon_for_display()
        if self is GeostoreFeaturePropertyIdProtoFieldType.POLYLINE:
            return polyline()
        if self is GeostoreFeaturePropertyIdProtoFieldType.RANK:
            return rank()
        if self is GeostoreFeaturePropertyIdProtoFieldType.RANK_SIGNAL:
            return rank_signal()
        if self is GeostoreFeaturePropertyIdProtoFieldType.REGULATED_AREA_RESTRICTION:
            return regulated_area_restriction()
        if self is GeostoreFeaturePropertyIdProtoFieldType.RELATED_BORDER:
            return related_border()
        if self is GeostoreFeaturePropertyIdProtoFieldType.RELATED_ENTRANCE:
            return related_entrance()
        if self is GeostoreFeaturePropertyIdProtoFieldType.RELATED_FEATURE:
            return related_feature()
        if self is GeostoreFeaturePropertyIdProtoFieldType.RELATED_TERMINAL_POINT:
            return related_terminal_point()
        if self is GeostoreFeaturePropertyIdProtoFieldType.RELATED_TIMEZONE:
            return related_timezone()
        if self is GeostoreFeaturePropertyIdProtoFieldType.RESTRICTION_GROUP_SEGMENT:
            return restriction_group_segment()
        if self is GeostoreFeaturePropertyIdProtoFieldType.ROAD_MONITOR_MONITORED_ROAD:
            return road_monitor_monitored_road()
        if self is GeostoreFeaturePropertyIdProtoFieldType.ROUTE_CHILD_TYPE:
            return route_child_type()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SCHOOL_DISTRICT_TYPE:
            return school_district_type()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_ADVISORY_MAXIMUM_SPEED:
            return segment_advisory_maximum_speed()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_AVERAGE_SPEED:
            return segment_average_speed()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_BARRIER:
            return segment_barrier()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_BICYCLE_FACILITY:
            return segment_bicycle_facility()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_BICYCLE_SAFETY:
            return segment_bicycle_safety()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_CONDITION:
            return segment_condition()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_CONSTRUCTION_BEGIN_DATE:
            return segment_construction_begin_date()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_CONSTRUCTION_END_DATE:
            return segment_construction_end_date()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_CONSTRUCTION_STATUS:
            return segment_construction_status()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_COVERED:
            return segment_covered()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_DISTANCE_TO_EDGE:
            return segment_distance_to_edge()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_EDGE_FOLLOWS_SEGMENT_BEGIN_FRACTION:
            return segment_edge_follows_segment_begin_fraction()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_EDGE_FOLLOWS_SEGMENT_END_FRACTION:
            return segment_edge_follows_segment_end_fraction()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_ELEVATION:
            return segment_elevation()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_ENDPOINT:
            return segment_endpoint()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_GRADE_LEVEL_LIST:
            return segment_grade_level_list()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_INTERNAL_DISALLOWED_CONNECTIONS:
            return segment_internal_disallowed_connections()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_INTERNAL_DISALLOWED_PRIMARY_CONNECTION:
            return segment_internal_disallowed_primary_connection()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_INTERNAL_TRAVEL_ALLOWANCE:
            return segment_internal_travel_allowance()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_INTERPOLATION_OFFSET_METERS:
            return segment_interpolation_offset_meters()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_IS_MAX_PERMITTED_SPEED_DERIVED:
            return segment_is_max_permitted_speed_derived()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_LANE:
            return segment_lane()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_LEGAL_MAXIMUM_SPEED:
            return segment_legal_maximum_speed()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_LEGAL_MINIMUM_SPEED:
            return segment_legal_minimum_speed()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_MAX_SPEED:
            return segment_max_speed()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_ON_RIGHT:
            return segment_on_right()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_PATH:
            return segment_path()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_PEDESTRIAN_CROSSING:
            return segment_pedestrian_crossing()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_PEDESTRIAN_FACILITY:
            return segment_pedestrian_facility()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_PEDESTRIAN_GRADE:
            return segment_pedestrian_grade()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_PRIORITY:
            return segment_priority()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_RAMP_MAX_CONNECTED_PRIORITY:
            return segment_ramp_max_connected_priority()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_RESTRICTION:
            return segment_restriction()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_ROAD_CAMERA:
            return segment_road_camera()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_ROAD_SIGN:
            return segment_road_sign()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_ROUTE:
            return segment_route()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_ROUTE_ASSOCIATION:
            return segment_route_association()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_SEPARATED_ROADWAYS:
            return segment_separated_roadways()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_SLOPE:
            return segment_slope()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_SURFACE:
            return segment_surface()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_SWEEP:
            return segment_sweep()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_TOLL_ROAD:
            return segment_toll_road()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_USAGE:
            return segment_usage()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SEGMENT_VISIBLE_LANDMARK:
            return segment_visible_landmark()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SIGN_COMPONENT:
            return sign_component()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SOCIAL_REFERENCE_CLAIMED_GAIA_ID:
            return social_reference_claimed_gaia_id()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SOURCE_INFO:
            return source_info()
        if self is GeostoreFeaturePropertyIdProtoFieldType.STATUS_CLOSED:
            return status_closed()
        if self is GeostoreFeaturePropertyIdProtoFieldType.STATUS_CLOSE_REASON:
            return status_close_reason()
        if self is GeostoreFeaturePropertyIdProtoFieldType.STATUS_END_AS_OF_DATE:
            return status_end_as_of_date()
        if self is GeostoreFeaturePropertyIdProtoFieldType.STATUS_END_DATE:
            return status_end_date()
        if self is GeostoreFeaturePropertyIdProtoFieldType.STATUS_REMOVED:
            return status_removed()
        if self is GeostoreFeaturePropertyIdProtoFieldType.STATUS_REMOVED_REASON:
            return status_removed_reason()
        if self is GeostoreFeaturePropertyIdProtoFieldType.STATUS_START_DATE:
            return status_start_date()
        if self is GeostoreFeaturePropertyIdProtoFieldType.STOREFRONT_GEOMETRY:
            return storefront_geometry()
        if self is GeostoreFeaturePropertyIdProtoFieldType.STOREFRONT_GEOMETRY_MODEL:
            return storefront_geometry_model()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SYNTHETIC_GEOMETRY:
            return synthetic_geometry()
        if self is GeostoreFeaturePropertyIdProtoFieldType.THREE_DIMENSIONAL_MODEL:
            return three_dimensional_model()
        if self is GeostoreFeaturePropertyIdProtoFieldType.TOLL_CLUSTER_INTERSECTION:
            return toll_cluster_intersection()
        if self is GeostoreFeaturePropertyIdProtoFieldType.TRANSIT_LINE_AGENCY:
            return transit_line_agency()
        if self is GeostoreFeaturePropertyIdProtoFieldType.TRANSIT_LINE_STATION:
            return transit_line_station()
        if self is GeostoreFeaturePropertyIdProtoFieldType.TRANSIT_LINE_VARIANT_LINE_CONCEPT:
            return transit_line_variant_line_concept()
        if self is GeostoreFeaturePropertyIdProtoFieldType.TRANSIT_LINE_VARIANT_STOP:
            return transit_line_variant_stop()
        if self is GeostoreFeaturePropertyIdProtoFieldType.TRANSIT_LINE_VEHICLE_TYPE:
            return transit_line_vehicle_type()
        if self is GeostoreFeaturePropertyIdProtoFieldType.TRANSIT_STATION_AGENCY_ASSOCIATION:
            return transit_station_agency_association()
        if self is GeostoreFeaturePropertyIdProtoFieldType.VERTICAL_ORDERING_LEVEL:
            return vertical_ordering_level()
        if self is GeostoreFeaturePropertyIdProtoFieldType.VISUALIZATION_AREA:
            return visualization_area()
        if self is GeostoreFeaturePropertyIdProtoFieldType.WATER_REMOVED_POLYGON:
            return water_removed_polygon()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_EMAIL_ADDRESS:
            return deprecated_do_not_use_email_address()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_RANK_GEOMETRY:
            return deprecated_do_not_use_rank_geometry()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_SEGMENT_INFO:
            return deprecated_do_not_use_segment_info()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_SEGMENT_LANE_LIST:
            return deprecated_do_not_use_segment_lane_list()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_SEGMENT_WRONG_WAY:
            return deprecated_do_not_use_segment_wrong_way()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_WEBSITE:
            return deprecated_do_not_use_website()
        if self is GeostoreFeaturePropertyIdProtoFieldType.FEATURE_ATTRIBUTE:
            return feature_attribute()
        if self is GeostoreFeaturePropertyIdProtoFieldType.SOCIAL_REFERENCE:
            return social_reference()
        if self is GeostoreFeaturePropertyIdProtoFieldType.CATEGORY:
            return category()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_CAPITAL:
            return deprecated_do_not_use_capital()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_DESCRIPTION:
            return deprecated_do_not_use_description()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_DISTINCT:
            return deprecated_do_not_use_distinct()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_DUPLICATE:
            return deprecated_do_not_use_duplicate()
        if self is GeostoreFeaturePropertyIdProtoFieldType.EDIT_PRECEDENCE:
            return edit_precedence()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_EDIT_PRECEDENCE:
            return deprecated_do_not_use_edit_precedence()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_ENTRANCE_TARGET:
            return deprecated_do_not_use_entrance_target()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_ESTABLISHMENT_PLACE_ACTION_PAGE:
            return deprecated_do_not_use_establishment_place_action_page()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_ESTABLISHMENT_TYPE:
            return deprecated_do_not_use_establishment_type()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_EVENT:
            return deprecated_do_not_use_event()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_GEOMETRIC_ACCURACY:
            return deprecated_do_not_use_geometric_accuracy()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_HIGHEST_GRADE:
            return deprecated_do_not_use_highest_grade()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_ID_TO_OVERRIDE:
            return deprecated_do_not_use_id_to_override()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_ISSUE_HISTORY:
            return deprecated_do_not_use_issue_history()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_ISSUE_METADATA:
            return deprecated_do_not_use_issue_metadata()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_KNOWLEDGE_GRAPH_ID:
            return deprecated_do_not_use_knowledge_graph_id()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_LOWEST_GRADE:
            return deprecated_do_not_use_lowest_grade()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_PAYMENT_TYPES:
            return deprecated_do_not_use_payment_types()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_PHOTO:
            return deprecated_do_not_use_photo()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_PHOTO_URL:
            return deprecated_do_not_use_photo_url()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_PLACE_CLOSED:
            return deprecated_do_not_use_place_closed()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_POPULATION:
            return deprecated_do_not_use_population()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_RANK_USER:
            return deprecated_do_not_use_rank_user()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_REMOVE_DUPLICATE:
            return deprecated_do_not_use_remove_duplicate()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_REMOVE_PLACE:
            return deprecated_do_not_use_remove_place()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_SCHOOL_TYPE:
            return deprecated_do_not_use_school_type()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_SEGMENT_ELEVATION_BEGIN:
            return deprecated_do_not_use_segment_elevation_begin()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_SEGMENT_ELEVATION_END:
            return deprecated_do_not_use_segment_elevation_end()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_SEGMENT_ELEVATION_MIDDLE:
            return deprecated_do_not_use_segment_elevation_middle()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_SYLLABUS:
            return deprecated_do_not_use_syllabus()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_TRACK_CLASS:
            return deprecated_do_not_use_track_class()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_VIEWCODE_INFO:
            return deprecated_do_not_use_viewcode_info()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_WORKAREA:
            return deprecated_do_not_use_workarea()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_INFERRED_GEOMETRY_INCLUDES_GEOMETRY_OF:
            return deprecated_do_not_use_inferred_geometry_includes_geometry_of()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_INFERRED_GEOMETRY_EXCLUDES_GEOMETRY_OF:
            return deprecated_do_not_use_inferred_geometry_excludes_geometry_of()
        if self is GeostoreFeaturePropertyIdProtoFieldType.DEPRECATED_DO_NOT_USE_TRANSIT_STATION_AGENCY:
            return deprecated_do_not_use_transit_station_agency()
