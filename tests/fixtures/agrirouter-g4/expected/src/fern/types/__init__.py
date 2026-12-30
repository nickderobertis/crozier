



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .application_capabilities import ApplicationCapabilities
    from .application_type import ApplicationType
    from .authorization_added_event_data import AuthorizationAddedEventData
    from .authorization_revoked_event_data import AuthorizationRevokedEventData
    from .compatible_application import CompatibleApplication
    from .compatible_applications_response import CompatibleApplicationsResponse
    from .endpoint import Endpoint
    from .endpoint_capability import EndpointCapability
    from .endpoint_capability_direction import EndpointCapabilityDirection
    from .endpoint_deleted_event_data import EndpointDeletedEventData
    from .endpoint_route_map import EndpointRouteMap
    from .endpoint_subscription import EndpointSubscription
    from .endpoint_type import EndpointType
    from .endpoint_type_to_create import EndpointTypeToCreate
    from .endpoints_list_changed_event_data import EndpointsListChangedEventData
    from .endpoints_list_response import EndpointsListResponse
    from .error_response import ErrorResponse
    from .file_received_event_data import FileReceivedEventData
    from .generic_event_data import (
        GenericEventData,
        GenericEventData_AuthorizationAdded,
        GenericEventData_AuthorizationRevoked,
        GenericEventData_EndpointDeleted,
        GenericEventData_EndpointsListChanged,
        GenericEventData_FileReceived,
        GenericEventData_MessageReceived,
    )
    from .message_confirmation import MessageConfirmation
    from .message_received_event_data import MessageReceivedEventData
    from .payload_uri import PayloadUri
    from .receive_events_request_types_item import ReceiveEventsRequestTypesItem
    from .routed_endpoints import RoutedEndpoints
    from .tenant_endpoint_capabilities import TenantEndpointCapabilities
    from .tenant_endpoint_info import TenantEndpointInfo
    from .tenant_info import TenantInfo
    from .tenants_list_response import TenantsListResponse
_dynamic_imports: typing.Dict[str, str] = {
    "ApplicationCapabilities": ".application_capabilities",
    "ApplicationType": ".application_type",
    "AuthorizationAddedEventData": ".authorization_added_event_data",
    "AuthorizationRevokedEventData": ".authorization_revoked_event_data",
    "CompatibleApplication": ".compatible_application",
    "CompatibleApplicationsResponse": ".compatible_applications_response",
    "Endpoint": ".endpoint",
    "EndpointCapability": ".endpoint_capability",
    "EndpointCapabilityDirection": ".endpoint_capability_direction",
    "EndpointDeletedEventData": ".endpoint_deleted_event_data",
    "EndpointRouteMap": ".endpoint_route_map",
    "EndpointSubscription": ".endpoint_subscription",
    "EndpointType": ".endpoint_type",
    "EndpointTypeToCreate": ".endpoint_type_to_create",
    "EndpointsListChangedEventData": ".endpoints_list_changed_event_data",
    "EndpointsListResponse": ".endpoints_list_response",
    "ErrorResponse": ".error_response",
    "FileReceivedEventData": ".file_received_event_data",
    "GenericEventData": ".generic_event_data",
    "GenericEventData_AuthorizationAdded": ".generic_event_data",
    "GenericEventData_AuthorizationRevoked": ".generic_event_data",
    "GenericEventData_EndpointDeleted": ".generic_event_data",
    "GenericEventData_EndpointsListChanged": ".generic_event_data",
    "GenericEventData_FileReceived": ".generic_event_data",
    "GenericEventData_MessageReceived": ".generic_event_data",
    "MessageConfirmation": ".message_confirmation",
    "MessageReceivedEventData": ".message_received_event_data",
    "PayloadUri": ".payload_uri",
    "ReceiveEventsRequestTypesItem": ".receive_events_request_types_item",
    "RoutedEndpoints": ".routed_endpoints",
    "TenantEndpointCapabilities": ".tenant_endpoint_capabilities",
    "TenantEndpointInfo": ".tenant_endpoint_info",
    "TenantInfo": ".tenant_info",
    "TenantsListResponse": ".tenants_list_response",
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
    "AuthorizationAddedEventData",
    "AuthorizationRevokedEventData",
    "CompatibleApplication",
    "CompatibleApplicationsResponse",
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
    "FileReceivedEventData",
    "GenericEventData",
    "GenericEventData_AuthorizationAdded",
    "GenericEventData_AuthorizationRevoked",
    "GenericEventData_EndpointDeleted",
    "GenericEventData_EndpointsListChanged",
    "GenericEventData_FileReceived",
    "GenericEventData_MessageReceived",
    "MessageConfirmation",
    "MessageReceivedEventData",
    "PayloadUri",
    "ReceiveEventsRequestTypesItem",
    "RoutedEndpoints",
    "TenantEndpointCapabilities",
    "TenantEndpointInfo",
    "TenantInfo",
    "TenantsListResponse",
]
