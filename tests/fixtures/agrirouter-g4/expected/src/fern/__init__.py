



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        ApplicationCapabilities,
        ApplicationType,
        AuthorizationAddedEventData,
        AuthorizationRevokedEventData,
        CompatibleApplication,
        CompatibleApplicationsResponse,
        Endpoint,
        EndpointCapability,
        EndpointCapabilityDirection,
        EndpointDeletedEventData,
        EndpointRouteMap,
        EndpointSubscription,
        EndpointType,
        EndpointTypeToCreate,
        EndpointsListChangedEventData,
        EndpointsListResponse,
        ErrorResponse,
        FileReceivedEventData,
        GenericEventData,
        GenericEventData_AuthorizationAdded,
        GenericEventData_AuthorizationRevoked,
        GenericEventData_EndpointDeleted,
        GenericEventData_EndpointsListChanged,
        GenericEventData_FileReceived,
        GenericEventData_MessageReceived,
        MessageConfirmation,
        MessageReceivedEventData,
        PayloadUri,
        ReceiveEventsRequestTypesItem,
        RoutedEndpoints,
        TenantEndpointCapabilities,
        TenantEndpointInfo,
        TenantInfo,
        TenantsListResponse,
    )
    from .errors import (
        BadGatewayError,
        BadRequestError,
        ContentTooLargeError,
        ForbiddenError,
        GatewayTimeoutError,
        InternalServerError,
        NotFoundError,
        ServiceUnavailableError,
        TooManyRequestsError,
        UnauthorizedError,
    )
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "ApplicationCapabilities": ".types",
    "ApplicationType": ".types",
    "AsyncFernApi": ".client",
    "AuthorizationAddedEventData": ".types",
    "AuthorizationRevokedEventData": ".types",
    "BadGatewayError": ".errors",
    "BadRequestError": ".errors",
    "CompatibleApplication": ".types",
    "CompatibleApplicationsResponse": ".types",
    "ContentTooLargeError": ".errors",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "Endpoint": ".types",
    "EndpointCapability": ".types",
    "EndpointCapabilityDirection": ".types",
    "EndpointDeletedEventData": ".types",
    "EndpointRouteMap": ".types",
    "EndpointSubscription": ".types",
    "EndpointType": ".types",
    "EndpointTypeToCreate": ".types",
    "EndpointsListChangedEventData": ".types",
    "EndpointsListResponse": ".types",
    "ErrorResponse": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "FileReceivedEventData": ".types",
    "ForbiddenError": ".errors",
    "GatewayTimeoutError": ".errors",
    "GenericEventData": ".types",
    "GenericEventData_AuthorizationAdded": ".types",
    "GenericEventData_AuthorizationRevoked": ".types",
    "GenericEventData_EndpointDeleted": ".types",
    "GenericEventData_EndpointsListChanged": ".types",
    "GenericEventData_FileReceived": ".types",
    "GenericEventData_MessageReceived": ".types",
    "InternalServerError": ".errors",
    "MessageConfirmation": ".types",
    "MessageReceivedEventData": ".types",
    "NotFoundError": ".errors",
    "PayloadUri": ".types",
    "ReceiveEventsRequestTypesItem": ".types",
    "RoutedEndpoints": ".types",
    "ServiceUnavailableError": ".errors",
    "TenantEndpointCapabilities": ".types",
    "TenantEndpointInfo": ".types",
    "TenantInfo": ".types",
    "TenantsListResponse": ".types",
    "TooManyRequestsError": ".errors",
    "UnauthorizedError": ".errors",
    "__version__": ".version",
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
    "ApplicationCapabilities",
    "ApplicationType",
    "AsyncFernApi",
    "AuthorizationAddedEventData",
    "AuthorizationRevokedEventData",
    "BadGatewayError",
    "BadRequestError",
    "CompatibleApplication",
    "CompatibleApplicationsResponse",
    "ContentTooLargeError",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "Endpoint",
    "EndpointCapability",
    "EndpointCapabilityDirection",
    "EndpointDeletedEventData",
    "EndpointRouteMap",
    "EndpointSubscription",
    "EndpointType",
    "EndpointTypeToCreate",
    "EndpointsListChangedEventData",
    "EndpointsListResponse",
    "ErrorResponse",
    "FernApi",
    "FernApiEnvironment",
    "FileReceivedEventData",
    "ForbiddenError",
    "GatewayTimeoutError",
    "GenericEventData",
    "GenericEventData_AuthorizationAdded",
    "GenericEventData_AuthorizationRevoked",
    "GenericEventData_EndpointDeleted",
    "GenericEventData_EndpointsListChanged",
    "GenericEventData_FileReceived",
    "GenericEventData_MessageReceived",
    "InternalServerError",
    "MessageConfirmation",
    "MessageReceivedEventData",
    "NotFoundError",
    "PayloadUri",
    "ReceiveEventsRequestTypesItem",
    "RoutedEndpoints",
    "ServiceUnavailableError",
    "TenantEndpointCapabilities",
    "TenantEndpointInfo",
    "TenantInfo",
    "TenantsListResponse",
    "TooManyRequestsError",
    "UnauthorizedError",
    "__version__",
]
