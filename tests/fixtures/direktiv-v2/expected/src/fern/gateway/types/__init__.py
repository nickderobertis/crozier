



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v2namespaces_namespace_gateway_consumers_response import (
        GetApiV2NamespacesNamespaceGatewayConsumersResponse,
    )
    from .get_api_v2namespaces_namespace_gateway_consumers_response_data_item import (
        GetApiV2NamespacesNamespaceGatewayConsumersResponseDataItem,
    )
    from .get_api_v2namespaces_namespace_gateway_info_response import GetApiV2NamespacesNamespaceGatewayInfoResponse
    from .get_api_v2namespaces_namespace_gateway_routes_response import GetApiV2NamespacesNamespaceGatewayRoutesResponse
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2NamespacesNamespaceGatewayConsumersResponse": ".get_api_v2namespaces_namespace_gateway_consumers_response",
    "GetApiV2NamespacesNamespaceGatewayConsumersResponseDataItem": ".get_api_v2namespaces_namespace_gateway_consumers_response_data_item",
    "GetApiV2NamespacesNamespaceGatewayInfoResponse": ".get_api_v2namespaces_namespace_gateway_info_response",
    "GetApiV2NamespacesNamespaceGatewayRoutesResponse": ".get_api_v2namespaces_namespace_gateway_routes_response",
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
    "GetApiV2NamespacesNamespaceGatewayConsumersResponse",
    "GetApiV2NamespacesNamespaceGatewayConsumersResponseDataItem",
    "GetApiV2NamespacesNamespaceGatewayInfoResponse",
    "GetApiV2NamespacesNamespaceGatewayRoutesResponse",
]
