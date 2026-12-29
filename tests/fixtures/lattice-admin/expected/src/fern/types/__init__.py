



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .circuit_breaker_config import CircuitBreakerConfig
    from .cluster_config import ClusterConfig
    from .cluster_config_load_balancer import ClusterConfigLoadBalancer
    from .cluster_config_type import ClusterConfigType
    from .cluster_info import ClusterInfo
    from .config_dump import ConfigDump
    from .endpoint_config import EndpointConfig
    from .endpoint_info import EndpointInfo
    from .error_response import ErrorResponse
    from .error_response_code import ErrorResponseCode
    from .error_response_details import ErrorResponseDetails
    from .grpc_health_check import GrpcHealthCheck
    from .health_check_config import HealthCheckConfig
    from .health_response import HealthResponse
    from .health_response_status import HealthResponseStatus
    from .http_health_check import HttpHealthCheck
    from .list_response import ListResponse
    from .listener_info import ListenerInfo
    from .listener_info_protocol import ListenerInfoProtocol
    from .log_level import LogLevel
    from .log_level_level import LogLevelLevel
    from .next_gen_health import NextGenHealth
    from .next_gen_health_components_value import NextGenHealthComponentsValue
    from .ready_response import ReadyResponse
    from .route_info import RouteInfo
    from .route_match import RouteMatch
    from .runtime_info import RuntimeInfo
    from .server_info import ServerInfo
    from .server_info_state import ServerInfoState
    from .stats import Stats
    from .tcp_health_check import TcpHealthCheck
_dynamic_imports: typing.Dict[str, str] = {
    "CircuitBreakerConfig": ".circuit_breaker_config",
    "ClusterConfig": ".cluster_config",
    "ClusterConfigLoadBalancer": ".cluster_config_load_balancer",
    "ClusterConfigType": ".cluster_config_type",
    "ClusterInfo": ".cluster_info",
    "ConfigDump": ".config_dump",
    "EndpointConfig": ".endpoint_config",
    "EndpointInfo": ".endpoint_info",
    "ErrorResponse": ".error_response",
    "ErrorResponseCode": ".error_response_code",
    "ErrorResponseDetails": ".error_response_details",
    "GrpcHealthCheck": ".grpc_health_check",
    "HealthCheckConfig": ".health_check_config",
    "HealthResponse": ".health_response",
    "HealthResponseStatus": ".health_response_status",
    "HttpHealthCheck": ".http_health_check",
    "ListResponse": ".list_response",
    "ListenerInfo": ".listener_info",
    "ListenerInfoProtocol": ".listener_info_protocol",
    "LogLevel": ".log_level",
    "LogLevelLevel": ".log_level_level",
    "NextGenHealth": ".next_gen_health",
    "NextGenHealthComponentsValue": ".next_gen_health_components_value",
    "ReadyResponse": ".ready_response",
    "RouteInfo": ".route_info",
    "RouteMatch": ".route_match",
    "RuntimeInfo": ".runtime_info",
    "ServerInfo": ".server_info",
    "ServerInfoState": ".server_info_state",
    "Stats": ".stats",
    "TcpHealthCheck": ".tcp_health_check",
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
    "CircuitBreakerConfig",
    "ClusterConfig",
    "ClusterConfigLoadBalancer",
    "ClusterConfigType",
    "ClusterInfo",
    "ConfigDump",
    "EndpointConfig",
    "EndpointInfo",
    "ErrorResponse",
    "ErrorResponseCode",
    "ErrorResponseDetails",
    "GrpcHealthCheck",
    "HealthCheckConfig",
    "HealthResponse",
    "HealthResponseStatus",
    "HttpHealthCheck",
    "ListResponse",
    "ListenerInfo",
    "ListenerInfoProtocol",
    "LogLevel",
    "LogLevelLevel",
    "NextGenHealth",
    "NextGenHealthComponentsValue",
    "ReadyResponse",
    "RouteInfo",
    "RouteMatch",
    "RuntimeInfo",
    "ServerInfo",
    "ServerInfoState",
    "Stats",
    "TcpHealthCheck",
]
