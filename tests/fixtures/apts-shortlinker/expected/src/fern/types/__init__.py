



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .action_type import ActionType
    from .analytics_query import AnalyticsQuery
    from .api_response_auth_success_response import ApiResponseAuthSuccessResponse
    from .api_response_auth_success_response_data import ApiResponseAuthSuccessResponseData
    from .api_response_batch_response import ApiResponseBatchResponse
    from .api_response_batch_response_data import ApiResponseBatchResponseData
    from .api_response_config_action_response import ApiResponseConfigActionResponse
    from .api_response_config_action_response_data import ApiResponseConfigActionResponseData
    from .api_response_config_item_response import ApiResponseConfigItemResponse
    from .api_response_config_item_response_data import ApiResponseConfigItemResponseData
    from .api_response_config_update_response import ApiResponseConfigUpdateResponse
    from .api_response_config_update_response_data import ApiResponseConfigUpdateResponseData
    from .api_response_device_analytics_response import ApiResponseDeviceAnalyticsResponse
    from .api_response_device_analytics_response_data import ApiResponseDeviceAnalyticsResponseData
    from .api_response_execute_and_save_response import ApiResponseExecuteAndSaveResponse
    from .api_response_execute_and_save_response_data import ApiResponseExecuteAndSaveResponseData
    from .api_response_import_response import ApiResponseImportResponse
    from .api_response_import_response_data import ApiResponseImportResponseData
    from .api_response_link_analytics import ApiResponseLinkAnalytics
    from .api_response_link_analytics_data import ApiResponseLinkAnalyticsData
    from .api_response_link_response import ApiResponseLinkResponse
    from .api_response_link_response_data import ApiResponseLinkResponseData
    from .api_response_message_response import ApiResponseMessageResponse
    from .api_response_message_response_data import ApiResponseMessageResponseData
    from .api_response_post_new_link import ApiResponsePostNewLink
    from .api_response_post_new_link_data import ApiResponsePostNewLinkData
    from .api_response_reload_response import ApiResponseReloadResponse
    from .api_response_reload_response_data import ApiResponseReloadResponseData
    from .api_response_stats_response import ApiResponseStatsResponse
    from .api_response_stats_response_data import ApiResponseStatsResponseData
    from .api_response_trend_data import ApiResponseTrendData
    from .api_response_trend_data_data import ApiResponseTrendDataData
    from .api_response_vec_config_history_response import ApiResponseVecConfigHistoryResponse
    from .api_response_vec_config_history_response_data_item import ApiResponseVecConfigHistoryResponseDataItem
    from .api_response_vec_config_item_response import ApiResponseVecConfigItemResponse
    from .api_response_vec_config_item_response_data_item import ApiResponseVecConfigItemResponseDataItem
    from .api_response_vec_config_schema import ApiResponseVecConfigSchema
    from .api_response_vec_config_schema_data_item import ApiResponseVecConfigSchemaDataItem
    from .api_response_vec_geo_stats import ApiResponseVecGeoStats
    from .api_response_vec_geo_stats_data_item import ApiResponseVecGeoStatsDataItem
    from .api_response_vec_referrer_stats import ApiResponseVecReferrerStats
    from .api_response_vec_referrer_stats_data_item import ApiResponseVecReferrerStatsDataItem
    from .api_response_vec_top_link import ApiResponseVecTopLink
    from .api_response_vec_top_link_data_item import ApiResponseVecTopLinkDataItem
    from .auth_success_response import AuthSuccessResponse
    from .batch_failed_item import BatchFailedItem
    from .batch_response import BatchResponse
    from .batch_update_item import BatchUpdateItem
    from .category_stats_response import CategoryStatsResponse
    from .config_action_request import ConfigActionRequest
    from .config_action_response import ConfigActionResponse
    from .config_history_response import ConfigHistoryResponse
    from .config_item_response import ConfigItemResponse
    from .config_schema import ConfigSchema
    from .config_update_response import ConfigUpdateResponse
    from .device_analytics_response import DeviceAnalyticsResponse
    from .enum_option import EnumOption
    from .error_code import ErrorCode
    from .execute_and_save_response import ExecuteAndSaveResponse
    from .export_query import ExportQuery
    from .geo_stats import GeoStats
    from .get_links_query import GetLinksQuery
    from .group_by import GroupBy
    from .health_cache_check import HealthCacheCheck
    from .health_checks import HealthChecks
    from .health_response import HealthResponse
    from .health_storage_backend import HealthStorageBackend
    from .health_storage_check import HealthStorageCheck
    from .history_query import HistoryQuery
    from .http_method import HttpMethod
    from .import_failed_item import ImportFailedItem
    from .import_mode import ImportMode
    from .import_response import ImportResponse
    from .link_analytics import LinkAnalytics
    from .link_response import LinkResponse
    from .message_response import MessageResponse
    from .paginated_response_vec_link_response import PaginatedResponseVecLinkResponse
    from .paginated_response_vec_link_response_data_item import PaginatedResponseVecLinkResponseDataItem
    from .pagination_info import PaginationInfo
    from .post_new_link import PostNewLink
    from .referrer_stats import ReferrerStats
    from .reload_response import ReloadResponse
    from .same_site_policy import SameSitePolicy
    from .stats_response import StatsResponse
    from .top_link import TopLink
    from .trend_data import TrendData
    from .value_type import ValueType
_dynamic_imports: typing.Dict[str, str] = {
    "ActionType": ".action_type",
    "AnalyticsQuery": ".analytics_query",
    "ApiResponseAuthSuccessResponse": ".api_response_auth_success_response",
    "ApiResponseAuthSuccessResponseData": ".api_response_auth_success_response_data",
    "ApiResponseBatchResponse": ".api_response_batch_response",
    "ApiResponseBatchResponseData": ".api_response_batch_response_data",
    "ApiResponseConfigActionResponse": ".api_response_config_action_response",
    "ApiResponseConfigActionResponseData": ".api_response_config_action_response_data",
    "ApiResponseConfigItemResponse": ".api_response_config_item_response",
    "ApiResponseConfigItemResponseData": ".api_response_config_item_response_data",
    "ApiResponseConfigUpdateResponse": ".api_response_config_update_response",
    "ApiResponseConfigUpdateResponseData": ".api_response_config_update_response_data",
    "ApiResponseDeviceAnalyticsResponse": ".api_response_device_analytics_response",
    "ApiResponseDeviceAnalyticsResponseData": ".api_response_device_analytics_response_data",
    "ApiResponseExecuteAndSaveResponse": ".api_response_execute_and_save_response",
    "ApiResponseExecuteAndSaveResponseData": ".api_response_execute_and_save_response_data",
    "ApiResponseImportResponse": ".api_response_import_response",
    "ApiResponseImportResponseData": ".api_response_import_response_data",
    "ApiResponseLinkAnalytics": ".api_response_link_analytics",
    "ApiResponseLinkAnalyticsData": ".api_response_link_analytics_data",
    "ApiResponseLinkResponse": ".api_response_link_response",
    "ApiResponseLinkResponseData": ".api_response_link_response_data",
    "ApiResponseMessageResponse": ".api_response_message_response",
    "ApiResponseMessageResponseData": ".api_response_message_response_data",
    "ApiResponsePostNewLink": ".api_response_post_new_link",
    "ApiResponsePostNewLinkData": ".api_response_post_new_link_data",
    "ApiResponseReloadResponse": ".api_response_reload_response",
    "ApiResponseReloadResponseData": ".api_response_reload_response_data",
    "ApiResponseStatsResponse": ".api_response_stats_response",
    "ApiResponseStatsResponseData": ".api_response_stats_response_data",
    "ApiResponseTrendData": ".api_response_trend_data",
    "ApiResponseTrendDataData": ".api_response_trend_data_data",
    "ApiResponseVecConfigHistoryResponse": ".api_response_vec_config_history_response",
    "ApiResponseVecConfigHistoryResponseDataItem": ".api_response_vec_config_history_response_data_item",
    "ApiResponseVecConfigItemResponse": ".api_response_vec_config_item_response",
    "ApiResponseVecConfigItemResponseDataItem": ".api_response_vec_config_item_response_data_item",
    "ApiResponseVecConfigSchema": ".api_response_vec_config_schema",
    "ApiResponseVecConfigSchemaDataItem": ".api_response_vec_config_schema_data_item",
    "ApiResponseVecGeoStats": ".api_response_vec_geo_stats",
    "ApiResponseVecGeoStatsDataItem": ".api_response_vec_geo_stats_data_item",
    "ApiResponseVecReferrerStats": ".api_response_vec_referrer_stats",
    "ApiResponseVecReferrerStatsDataItem": ".api_response_vec_referrer_stats_data_item",
    "ApiResponseVecTopLink": ".api_response_vec_top_link",
    "ApiResponseVecTopLinkDataItem": ".api_response_vec_top_link_data_item",
    "AuthSuccessResponse": ".auth_success_response",
    "BatchFailedItem": ".batch_failed_item",
    "BatchResponse": ".batch_response",
    "BatchUpdateItem": ".batch_update_item",
    "CategoryStatsResponse": ".category_stats_response",
    "ConfigActionRequest": ".config_action_request",
    "ConfigActionResponse": ".config_action_response",
    "ConfigHistoryResponse": ".config_history_response",
    "ConfigItemResponse": ".config_item_response",
    "ConfigSchema": ".config_schema",
    "ConfigUpdateResponse": ".config_update_response",
    "DeviceAnalyticsResponse": ".device_analytics_response",
    "EnumOption": ".enum_option",
    "ErrorCode": ".error_code",
    "ExecuteAndSaveResponse": ".execute_and_save_response",
    "ExportQuery": ".export_query",
    "GeoStats": ".geo_stats",
    "GetLinksQuery": ".get_links_query",
    "GroupBy": ".group_by",
    "HealthCacheCheck": ".health_cache_check",
    "HealthChecks": ".health_checks",
    "HealthResponse": ".health_response",
    "HealthStorageBackend": ".health_storage_backend",
    "HealthStorageCheck": ".health_storage_check",
    "HistoryQuery": ".history_query",
    "HttpMethod": ".http_method",
    "ImportFailedItem": ".import_failed_item",
    "ImportMode": ".import_mode",
    "ImportResponse": ".import_response",
    "LinkAnalytics": ".link_analytics",
    "LinkResponse": ".link_response",
    "MessageResponse": ".message_response",
    "PaginatedResponseVecLinkResponse": ".paginated_response_vec_link_response",
    "PaginatedResponseVecLinkResponseDataItem": ".paginated_response_vec_link_response_data_item",
    "PaginationInfo": ".pagination_info",
    "PostNewLink": ".post_new_link",
    "ReferrerStats": ".referrer_stats",
    "ReloadResponse": ".reload_response",
    "SameSitePolicy": ".same_site_policy",
    "StatsResponse": ".stats_response",
    "TopLink": ".top_link",
    "TrendData": ".trend_data",
    "ValueType": ".value_type",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "ActionType",
    "AnalyticsQuery",
    "ApiResponseAuthSuccessResponse",
    "ApiResponseAuthSuccessResponseData",
    "ApiResponseBatchResponse",
    "ApiResponseBatchResponseData",
    "ApiResponseConfigActionResponse",
    "ApiResponseConfigActionResponseData",
    "ApiResponseConfigItemResponse",
    "ApiResponseConfigItemResponseData",
    "ApiResponseConfigUpdateResponse",
    "ApiResponseConfigUpdateResponseData",
    "ApiResponseDeviceAnalyticsResponse",
    "ApiResponseDeviceAnalyticsResponseData",
    "ApiResponseExecuteAndSaveResponse",
    "ApiResponseExecuteAndSaveResponseData",
    "ApiResponseImportResponse",
    "ApiResponseImportResponseData",
    "ApiResponseLinkAnalytics",
    "ApiResponseLinkAnalyticsData",
    "ApiResponseLinkResponse",
    "ApiResponseLinkResponseData",
    "ApiResponseMessageResponse",
    "ApiResponseMessageResponseData",
    "ApiResponsePostNewLink",
    "ApiResponsePostNewLinkData",
    "ApiResponseReloadResponse",
    "ApiResponseReloadResponseData",
    "ApiResponseStatsResponse",
    "ApiResponseStatsResponseData",
    "ApiResponseTrendData",
    "ApiResponseTrendDataData",
    "ApiResponseVecConfigHistoryResponse",
    "ApiResponseVecConfigHistoryResponseDataItem",
    "ApiResponseVecConfigItemResponse",
    "ApiResponseVecConfigItemResponseDataItem",
    "ApiResponseVecConfigSchema",
    "ApiResponseVecConfigSchemaDataItem",
    "ApiResponseVecGeoStats",
    "ApiResponseVecGeoStatsDataItem",
    "ApiResponseVecReferrerStats",
    "ApiResponseVecReferrerStatsDataItem",
    "ApiResponseVecTopLink",
    "ApiResponseVecTopLinkDataItem",
    "AuthSuccessResponse",
    "BatchFailedItem",
    "BatchResponse",
    "BatchUpdateItem",
    "CategoryStatsResponse",
    "ConfigActionRequest",
    "ConfigActionResponse",
    "ConfigHistoryResponse",
    "ConfigItemResponse",
    "ConfigSchema",
    "ConfigUpdateResponse",
    "DeviceAnalyticsResponse",
    "EnumOption",
    "ErrorCode",
    "ExecuteAndSaveResponse",
    "ExportQuery",
    "GeoStats",
    "GetLinksQuery",
    "GroupBy",
    "HealthCacheCheck",
    "HealthChecks",
    "HealthResponse",
    "HealthStorageBackend",
    "HealthStorageCheck",
    "HistoryQuery",
    "HttpMethod",
    "ImportFailedItem",
    "ImportMode",
    "ImportResponse",
    "LinkAnalytics",
    "LinkResponse",
    "MessageResponse",
    "PaginatedResponseVecLinkResponse",
    "PaginatedResponseVecLinkResponseDataItem",
    "PaginationInfo",
    "PostNewLink",
    "ReferrerStats",
    "ReloadResponse",
    "SameSitePolicy",
    "StatsResponse",
    "TopLink",
    "TrendData",
    "ValueType",
]
