



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v2namespaces_namespace_services_response import GetApiV2NamespacesNamespaceServicesResponse
    from .get_api_v2namespaces_namespace_services_response_data_item import (
        GetApiV2NamespacesNamespaceServicesResponseDataItem,
    )
    from .get_api_v2namespaces_namespace_services_response_data_item_conditions_item import (
        GetApiV2NamespacesNamespaceServicesResponseDataItemConditionsItem,
    )
    from .get_api_v2namespaces_namespace_services_response_data_item_envs_item import (
        GetApiV2NamespacesNamespaceServicesResponseDataItemEnvsItem,
    )
    from .get_api_v2namespaces_namespace_services_service_id_pods_response import (
        GetApiV2NamespacesNamespaceServicesServiceIdPodsResponse,
    )
    from .get_api_v2namespaces_namespace_services_service_id_pods_response_data_item import (
        GetApiV2NamespacesNamespaceServicesServiceIdPodsResponseDataItem,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2NamespacesNamespaceServicesResponse": ".get_api_v2namespaces_namespace_services_response",
    "GetApiV2NamespacesNamespaceServicesResponseDataItem": ".get_api_v2namespaces_namespace_services_response_data_item",
    "GetApiV2NamespacesNamespaceServicesResponseDataItemConditionsItem": ".get_api_v2namespaces_namespace_services_response_data_item_conditions_item",
    "GetApiV2NamespacesNamespaceServicesResponseDataItemEnvsItem": ".get_api_v2namespaces_namespace_services_response_data_item_envs_item",
    "GetApiV2NamespacesNamespaceServicesServiceIdPodsResponse": ".get_api_v2namespaces_namespace_services_service_id_pods_response",
    "GetApiV2NamespacesNamespaceServicesServiceIdPodsResponseDataItem": ".get_api_v2namespaces_namespace_services_service_id_pods_response_data_item",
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
    "GetApiV2NamespacesNamespaceServicesResponse",
    "GetApiV2NamespacesNamespaceServicesResponseDataItem",
    "GetApiV2NamespacesNamespaceServicesResponseDataItemConditionsItem",
    "GetApiV2NamespacesNamespaceServicesResponseDataItemEnvsItem",
    "GetApiV2NamespacesNamespaceServicesServiceIdPodsResponse",
    "GetApiV2NamespacesNamespaceServicesServiceIdPodsResponseDataItem",
]
