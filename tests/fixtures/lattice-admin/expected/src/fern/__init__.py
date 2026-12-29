



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        CircuitBreakerConfig,
        ClusterConfig,
        ClusterConfigLoadBalancer,
        ClusterConfigType,
        ClusterInfo,
        ConfigDump,
        EndpointConfig,
        EndpointInfo,
        ErrorResponse,
        ErrorResponseCode,
        ErrorResponseDetails,
        GrpcHealthCheck,
        HealthCheckConfig,
        HealthResponse,
        HealthResponseStatus,
        HttpHealthCheck,
        ListResponse,
        ListenerInfo,
        ListenerInfoProtocol,
        LogLevel,
        LogLevelLevel,
        NextGenHealth,
        NextGenHealthComponentsValue,
        ReadyResponse,
        RouteInfo,
        RouteMatch,
        RuntimeInfo,
        ServerInfo,
        ServerInfoState,
        Stats,
        TcpHealthCheck,
    )
    from .errors import (
        BadRequestError,
        ConflictError,
        ForbiddenError,
        NotFoundError,
        ServiceUnavailableError,
        UnauthorizedError,
    )
    from . import clusters, config, health, info, next_gen, routes, runtime, stats
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .clusters import ListClusterEndpointsResponse, ListClustersRequestOrder, ListClustersResponse
    from .config import (
        GetFiltersResponse,
        GetFiltersResponseFilterChainsItem,
        GetFiltersResponseFilterChainsItemFiltersItem,
        ListListenersResponse,
        ValidateConfigResponse,
    )
    from .environment import FernApiEnvironment
    from .info import GetVersionResponse
    from .routes import ListRoutesResponse
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "CircuitBreakerConfig": ".types",
    "ClusterConfig": ".types",
    "ClusterConfigLoadBalancer": ".types",
    "ClusterConfigType": ".types",
    "ClusterInfo": ".types",
    "ConfigDump": ".types",
    "ConflictError": ".errors",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "EndpointConfig": ".types",
    "EndpointInfo": ".types",
    "ErrorResponse": ".types",
    "ErrorResponseCode": ".types",
    "ErrorResponseDetails": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "ForbiddenError": ".errors",
    "GetFiltersResponse": ".config",
    "GetFiltersResponseFilterChainsItem": ".config",
    "GetFiltersResponseFilterChainsItemFiltersItem": ".config",
    "GetVersionResponse": ".info",
    "GrpcHealthCheck": ".types",
    "HealthCheckConfig": ".types",
    "HealthResponse": ".types",
    "HealthResponseStatus": ".types",
    "HttpHealthCheck": ".types",
    "ListClusterEndpointsResponse": ".clusters",
    "ListClustersRequestOrder": ".clusters",
    "ListClustersResponse": ".clusters",
    "ListListenersResponse": ".config",
    "ListResponse": ".types",
    "ListRoutesResponse": ".routes",
    "ListenerInfo": ".types",
    "ListenerInfoProtocol": ".types",
    "LogLevel": ".types",
    "LogLevelLevel": ".types",
    "NextGenHealth": ".types",
    "NextGenHealthComponentsValue": ".types",
    "NotFoundError": ".errors",
    "ReadyResponse": ".types",
    "RouteInfo": ".types",
    "RouteMatch": ".types",
    "RuntimeInfo": ".types",
    "ServerInfo": ".types",
    "ServerInfoState": ".types",
    "ServiceUnavailableError": ".errors",
    "Stats": ".types",
    "TcpHealthCheck": ".types",
    "UnauthorizedError": ".errors",
    "ValidateConfigResponse": ".config",
    "__version__": ".version",
    "clusters": ".clusters",
    "config": ".config",
    "health": ".health",
    "info": ".info",
    "next_gen": ".next_gen",
    "routes": ".routes",
    "runtime": ".runtime",
    "stats": ".stats",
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
    "AsyncFernApi",
    "BadRequestError",
    "CircuitBreakerConfig",
    "ClusterConfig",
    "ClusterConfigLoadBalancer",
    "ClusterConfigType",
    "ClusterInfo",
    "ConfigDump",
    "ConflictError",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "EndpointConfig",
    "EndpointInfo",
    "ErrorResponse",
    "ErrorResponseCode",
    "ErrorResponseDetails",
    "FernApi",
    "FernApiEnvironment",
    "ForbiddenError",
    "GetFiltersResponse",
    "GetFiltersResponseFilterChainsItem",
    "GetFiltersResponseFilterChainsItemFiltersItem",
    "GetVersionResponse",
    "GrpcHealthCheck",
    "HealthCheckConfig",
    "HealthResponse",
    "HealthResponseStatus",
    "HttpHealthCheck",
    "ListClusterEndpointsResponse",
    "ListClustersRequestOrder",
    "ListClustersResponse",
    "ListListenersResponse",
    "ListResponse",
    "ListRoutesResponse",
    "ListenerInfo",
    "ListenerInfoProtocol",
    "LogLevel",
    "LogLevelLevel",
    "NextGenHealth",
    "NextGenHealthComponentsValue",
    "NotFoundError",
    "ReadyResponse",
    "RouteInfo",
    "RouteMatch",
    "RuntimeInfo",
    "ServerInfo",
    "ServerInfoState",
    "ServiceUnavailableError",
    "Stats",
    "TcpHealthCheck",
    "UnauthorizedError",
    "ValidateConfigResponse",
    "__version__",
    "clusters",
    "config",
    "health",
    "info",
    "next_gen",
    "routes",
    "runtime",
    "stats",
]
