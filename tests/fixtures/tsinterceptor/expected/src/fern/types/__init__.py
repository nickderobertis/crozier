



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .aggregate_response import AggregateResponse
    from .aggregate_response_data_item import AggregateResponseDataItem
    from .aggregate_response_query import AggregateResponseQuery
    from .aggregate_response_query_filters import AggregateResponseQueryFilters
    from .aggregate_response_query_time_range import AggregateResponseQueryTimeRange
    from .alert import Alert
    from .alert_aggregate_query import AlertAggregateQuery
    from .alert_aggregate_query_dimension import AlertAggregateQueryDimension
    from .alert_filter import AlertFilter
    from .alert_origin import AlertOrigin
    from .alert_time_series_query import AlertTimeSeriesQuery
    from .alert_time_series_query_dimension import AlertTimeSeriesQueryDimension
    from .alert_time_series_query_time_unit import AlertTimeSeriesQueryTimeUnit
    from .bad_request_error_body import BadRequestErrorBody
    from .bridge_status import BridgeStatus
    from .bridge_status_configuration import BridgeStatusConfiguration
    from .client import Client
    from .client_compliance_data import ClientComplianceData
    from .client_compliance_data_type import ClientComplianceDataType
    from .client_endpoint_log_entry import ClientEndpointLogEntry
    from .client_server_data import ClientServerData
    from .client_server_relationship_with_client import ClientServerRelationshipWithClient
    from .client_server_relationship_with_server import ClientServerRelationshipWithServer
    from .client_settings import ClientSettings
    from .client_settings_log_level import ClientSettingsLogLevel
    from .compliance_data import ComplianceData
    from .dimensions_response import DimensionsResponse
    from .dimensions_response_query import DimensionsResponseQuery
    from .dimensions_response_query_dimensions_item import DimensionsResponseQueryDimensionsItem
    from .dimensions_response_query_filters import DimensionsResponseQueryFilters
    from .dimensions_response_query_time_range import DimensionsResponseQueryTimeRange
    from .error import Error
    from .interceptor import Interceptor
    from .interceptor_hook import InterceptorHook
    from .interceptor_hook_phase import InterceptorHookPhase
    from .interceptor_mode import InterceptorMode
    from .interceptor_type import InterceptorType
    from .internal_server_error_body import InternalServerErrorBody
    from .mcp_host_settings import McpHostSettings
    from .mcp_host_settings_server_info import McpHostSettingsServerInfo
    from .mcp_server import McpServer
    from .mcp_server_config import (
        McpServerConfig,
        McpServerConfig_Sse,
        McpServerConfig_Stdio,
        McpServerConfig_Streamable,
    )
    from .mcp_server_config_sse import McpServerConfigSse
    from .mcp_server_config_stdio import McpServerConfigStdio
    from .mcp_server_config_streamable import McpServerConfigStreamable
    from .mcp_server_security import McpServerSecurity
    from .mcp_server_status import McpServerStatus
    from .mcp_server_status_server_info import McpServerStatusServerInfo
    from .message import Message
    from .message_filter_context import MessageFilterContext
    from .message_response import MessageResponse
    from .meta import Meta
    from .meta_api_version import MetaApiVersion
    from .not_found_error_body import NotFoundErrorBody
    from .pagination import Pagination
    from .pagination_sort import PaginationSort
    from .policy import Policy
    from .policy_rules_item import PolicyRulesItem
    from .policy_rules_item_conditions import PolicyRulesItemConditions
    from .policy_rules_item_type import PolicyRulesItemType
    from .server_endpoint_config import ServerEndpointConfig
    from .server_endpoint_config_mode import ServerEndpointConfigMode
    from .server_info import ServerInfo
    from .server_status import ServerStatus
    from .system_compliance_data import SystemComplianceData
    from .time_series_response import TimeSeriesResponse
    from .time_series_response_data_item import TimeSeriesResponseDataItem
    from .time_series_response_query import TimeSeriesResponseQuery
    from .time_series_response_query_filters import TimeSeriesResponseQueryFilters
    from .time_series_response_query_time_range import TimeSeriesResponseQueryTimeRange
    from .time_series_response_query_time_unit import TimeSeriesResponseQueryTimeUnit
    from .unauthorized_error_body import UnauthorizedErrorBody
_dynamic_imports: typing.Dict[str, str] = {
    "AggregateResponse": ".aggregate_response",
    "AggregateResponseDataItem": ".aggregate_response_data_item",
    "AggregateResponseQuery": ".aggregate_response_query",
    "AggregateResponseQueryFilters": ".aggregate_response_query_filters",
    "AggregateResponseQueryTimeRange": ".aggregate_response_query_time_range",
    "Alert": ".alert",
    "AlertAggregateQuery": ".alert_aggregate_query",
    "AlertAggregateQueryDimension": ".alert_aggregate_query_dimension",
    "AlertFilter": ".alert_filter",
    "AlertOrigin": ".alert_origin",
    "AlertTimeSeriesQuery": ".alert_time_series_query",
    "AlertTimeSeriesQueryDimension": ".alert_time_series_query_dimension",
    "AlertTimeSeriesQueryTimeUnit": ".alert_time_series_query_time_unit",
    "BadRequestErrorBody": ".bad_request_error_body",
    "BridgeStatus": ".bridge_status",
    "BridgeStatusConfiguration": ".bridge_status_configuration",
    "Client": ".client",
    "ClientComplianceData": ".client_compliance_data",
    "ClientComplianceDataType": ".client_compliance_data_type",
    "ClientEndpointLogEntry": ".client_endpoint_log_entry",
    "ClientServerData": ".client_server_data",
    "ClientServerRelationshipWithClient": ".client_server_relationship_with_client",
    "ClientServerRelationshipWithServer": ".client_server_relationship_with_server",
    "ClientSettings": ".client_settings",
    "ClientSettingsLogLevel": ".client_settings_log_level",
    "ComplianceData": ".compliance_data",
    "DimensionsResponse": ".dimensions_response",
    "DimensionsResponseQuery": ".dimensions_response_query",
    "DimensionsResponseQueryDimensionsItem": ".dimensions_response_query_dimensions_item",
    "DimensionsResponseQueryFilters": ".dimensions_response_query_filters",
    "DimensionsResponseQueryTimeRange": ".dimensions_response_query_time_range",
    "Error": ".error",
    "Interceptor": ".interceptor",
    "InterceptorHook": ".interceptor_hook",
    "InterceptorHookPhase": ".interceptor_hook_phase",
    "InterceptorMode": ".interceptor_mode",
    "InterceptorType": ".interceptor_type",
    "InternalServerErrorBody": ".internal_server_error_body",
    "McpHostSettings": ".mcp_host_settings",
    "McpHostSettingsServerInfo": ".mcp_host_settings_server_info",
    "McpServer": ".mcp_server",
    "McpServerConfig": ".mcp_server_config",
    "McpServerConfigSse": ".mcp_server_config_sse",
    "McpServerConfigStdio": ".mcp_server_config_stdio",
    "McpServerConfigStreamable": ".mcp_server_config_streamable",
    "McpServerConfig_Sse": ".mcp_server_config",
    "McpServerConfig_Stdio": ".mcp_server_config",
    "McpServerConfig_Streamable": ".mcp_server_config",
    "McpServerSecurity": ".mcp_server_security",
    "McpServerStatus": ".mcp_server_status",
    "McpServerStatusServerInfo": ".mcp_server_status_server_info",
    "Message": ".message",
    "MessageFilterContext": ".message_filter_context",
    "MessageResponse": ".message_response",
    "Meta": ".meta",
    "MetaApiVersion": ".meta_api_version",
    "NotFoundErrorBody": ".not_found_error_body",
    "Pagination": ".pagination",
    "PaginationSort": ".pagination_sort",
    "Policy": ".policy",
    "PolicyRulesItem": ".policy_rules_item",
    "PolicyRulesItemConditions": ".policy_rules_item_conditions",
    "PolicyRulesItemType": ".policy_rules_item_type",
    "ServerEndpointConfig": ".server_endpoint_config",
    "ServerEndpointConfigMode": ".server_endpoint_config_mode",
    "ServerInfo": ".server_info",
    "ServerStatus": ".server_status",
    "SystemComplianceData": ".system_compliance_data",
    "TimeSeriesResponse": ".time_series_response",
    "TimeSeriesResponseDataItem": ".time_series_response_data_item",
    "TimeSeriesResponseQuery": ".time_series_response_query",
    "TimeSeriesResponseQueryFilters": ".time_series_response_query_filters",
    "TimeSeriesResponseQueryTimeRange": ".time_series_response_query_time_range",
    "TimeSeriesResponseQueryTimeUnit": ".time_series_response_query_time_unit",
    "UnauthorizedErrorBody": ".unauthorized_error_body",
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
    "AggregateResponse",
    "AggregateResponseDataItem",
    "AggregateResponseQuery",
    "AggregateResponseQueryFilters",
    "AggregateResponseQueryTimeRange",
    "Alert",
    "AlertAggregateQuery",
    "AlertAggregateQueryDimension",
    "AlertFilter",
    "AlertOrigin",
    "AlertTimeSeriesQuery",
    "AlertTimeSeriesQueryDimension",
    "AlertTimeSeriesQueryTimeUnit",
    "BadRequestErrorBody",
    "BridgeStatus",
    "BridgeStatusConfiguration",
    "Client",
    "ClientComplianceData",
    "ClientComplianceDataType",
    "ClientEndpointLogEntry",
    "ClientServerData",
    "ClientServerRelationshipWithClient",
    "ClientServerRelationshipWithServer",
    "ClientSettings",
    "ClientSettingsLogLevel",
    "ComplianceData",
    "DimensionsResponse",
    "DimensionsResponseQuery",
    "DimensionsResponseQueryDimensionsItem",
    "DimensionsResponseQueryFilters",
    "DimensionsResponseQueryTimeRange",
    "Error",
    "Interceptor",
    "InterceptorHook",
    "InterceptorHookPhase",
    "InterceptorMode",
    "InterceptorType",
    "InternalServerErrorBody",
    "McpHostSettings",
    "McpHostSettingsServerInfo",
    "McpServer",
    "McpServerConfig",
    "McpServerConfigSse",
    "McpServerConfigStdio",
    "McpServerConfigStreamable",
    "McpServerConfig_Sse",
    "McpServerConfig_Stdio",
    "McpServerConfig_Streamable",
    "McpServerSecurity",
    "McpServerStatus",
    "McpServerStatusServerInfo",
    "Message",
    "MessageFilterContext",
    "MessageResponse",
    "Meta",
    "MetaApiVersion",
    "NotFoundErrorBody",
    "Pagination",
    "PaginationSort",
    "Policy",
    "PolicyRulesItem",
    "PolicyRulesItemConditions",
    "PolicyRulesItemType",
    "ServerEndpointConfig",
    "ServerEndpointConfigMode",
    "ServerInfo",
    "ServerStatus",
    "SystemComplianceData",
    "TimeSeriesResponse",
    "TimeSeriesResponseDataItem",
    "TimeSeriesResponseQuery",
    "TimeSeriesResponseQueryFilters",
    "TimeSeriesResponseQueryTimeRange",
    "TimeSeriesResponseQueryTimeUnit",
    "UnauthorizedErrorBody",
]
