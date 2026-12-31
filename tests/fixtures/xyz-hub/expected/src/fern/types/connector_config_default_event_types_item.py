

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConnectorConfigDefaultEventTypesItem(enum.StrEnum):
    MODIFY_SPACE_EVENT_REQUEST = "ModifySpaceEvent.request"
    MODIFY_SPACE_EVENT_RESPONSE = "ModifySpaceEvent.response"
    GET_STATISTICS_EVENT_REQUEST = "GetStatisticsEvent.request"
    GET_STATISTICS_EVENT_RESPONSE = "GetStatisticsEvent.response"
    GET_FEATURES_BY_ID_EVENT_REQUEST = "GetFeaturesByIdEvent.request"
    GET_FEATURES_BY_ID_EVENT_RESPONSE = "GetFeaturesByIdEvent.response"
    SEARCH_FOR_FEATURES_EVENT_REQUEST = "SearchForFeaturesEvent.request"
    SEARCH_FOR_FEATURES_EVENT_RESPONSE = "SearchForFeaturesEvent.response"
    ITERATE_FEATURES_EVENT_REQUEST = "IterateFeaturesEvent.request"
    ITERATE_FEATURES_EVENT_RESPONSE = "IterateFeaturesEvent.response"
    GET_FEATURES_BY_TILE_EVENT_REQUEST = "GetFeaturesByTileEvent.request"
    GET_FEATURES_BY_TILE_EVENT_RESPONSE = "GetFeaturesByTileEvent.response"
    GET_FEATURES_BY_B_BOX_EVENT_REQUEST = "GetFeaturesByBBoxEvent.request"
    GET_FEATURES_BY_B_BOX_EVENT_RESPONSE = "GetFeaturesByBBoxEvent.response"
    GET_FEATURES_BY_GEOMETRY_EVENT_REQUEST = "GetFeaturesByGeometryEvent.request"
    GET_FEATURES_BY_GEOMETRY_EVENT_RESPONSE = "GetFeaturesByGeometryEvent.response"
    MODIFY_FEATURES_EVENT_REQUEST = "ModifyFeaturesEvent.request"
    MODIFY_FEATURES_EVENT_RESPONSE = "ModifyFeaturesEvent.response"
    CONTENT_MODIFIED_NOTIFICATION_REQUEST = "ContentModifiedNotification.request"

    def visit(
        self,
        modify_space_event_request: typing.Callable[[], T_Result],
        modify_space_event_response: typing.Callable[[], T_Result],
        get_statistics_event_request: typing.Callable[[], T_Result],
        get_statistics_event_response: typing.Callable[[], T_Result],
        get_features_by_id_event_request: typing.Callable[[], T_Result],
        get_features_by_id_event_response: typing.Callable[[], T_Result],
        search_for_features_event_request: typing.Callable[[], T_Result],
        search_for_features_event_response: typing.Callable[[], T_Result],
        iterate_features_event_request: typing.Callable[[], T_Result],
        iterate_features_event_response: typing.Callable[[], T_Result],
        get_features_by_tile_event_request: typing.Callable[[], T_Result],
        get_features_by_tile_event_response: typing.Callable[[], T_Result],
        get_features_by_b_box_event_request: typing.Callable[[], T_Result],
        get_features_by_b_box_event_response: typing.Callable[[], T_Result],
        get_features_by_geometry_event_request: typing.Callable[[], T_Result],
        get_features_by_geometry_event_response: typing.Callable[[], T_Result],
        modify_features_event_request: typing.Callable[[], T_Result],
        modify_features_event_response: typing.Callable[[], T_Result],
        content_modified_notification_request: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ConnectorConfigDefaultEventTypesItem.MODIFY_SPACE_EVENT_REQUEST:
            return modify_space_event_request()
        if self is ConnectorConfigDefaultEventTypesItem.MODIFY_SPACE_EVENT_RESPONSE:
            return modify_space_event_response()
        if self is ConnectorConfigDefaultEventTypesItem.GET_STATISTICS_EVENT_REQUEST:
            return get_statistics_event_request()
        if self is ConnectorConfigDefaultEventTypesItem.GET_STATISTICS_EVENT_RESPONSE:
            return get_statistics_event_response()
        if self is ConnectorConfigDefaultEventTypesItem.GET_FEATURES_BY_ID_EVENT_REQUEST:
            return get_features_by_id_event_request()
        if self is ConnectorConfigDefaultEventTypesItem.GET_FEATURES_BY_ID_EVENT_RESPONSE:
            return get_features_by_id_event_response()
        if self is ConnectorConfigDefaultEventTypesItem.SEARCH_FOR_FEATURES_EVENT_REQUEST:
            return search_for_features_event_request()
        if self is ConnectorConfigDefaultEventTypesItem.SEARCH_FOR_FEATURES_EVENT_RESPONSE:
            return search_for_features_event_response()
        if self is ConnectorConfigDefaultEventTypesItem.ITERATE_FEATURES_EVENT_REQUEST:
            return iterate_features_event_request()
        if self is ConnectorConfigDefaultEventTypesItem.ITERATE_FEATURES_EVENT_RESPONSE:
            return iterate_features_event_response()
        if self is ConnectorConfigDefaultEventTypesItem.GET_FEATURES_BY_TILE_EVENT_REQUEST:
            return get_features_by_tile_event_request()
        if self is ConnectorConfigDefaultEventTypesItem.GET_FEATURES_BY_TILE_EVENT_RESPONSE:
            return get_features_by_tile_event_response()
        if self is ConnectorConfigDefaultEventTypesItem.GET_FEATURES_BY_B_BOX_EVENT_REQUEST:
            return get_features_by_b_box_event_request()
        if self is ConnectorConfigDefaultEventTypesItem.GET_FEATURES_BY_B_BOX_EVENT_RESPONSE:
            return get_features_by_b_box_event_response()
        if self is ConnectorConfigDefaultEventTypesItem.GET_FEATURES_BY_GEOMETRY_EVENT_REQUEST:
            return get_features_by_geometry_event_request()
        if self is ConnectorConfigDefaultEventTypesItem.GET_FEATURES_BY_GEOMETRY_EVENT_RESPONSE:
            return get_features_by_geometry_event_response()
        if self is ConnectorConfigDefaultEventTypesItem.MODIFY_FEATURES_EVENT_REQUEST:
            return modify_features_event_request()
        if self is ConnectorConfigDefaultEventTypesItem.MODIFY_FEATURES_EVENT_RESPONSE:
            return modify_features_event_response()
        if self is ConnectorConfigDefaultEventTypesItem.CONTENT_MODIFIED_NOTIFICATION_REQUEST:
            return content_modified_notification_request()
