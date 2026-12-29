



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v2namespaces_namespace_logs_response import GetApiV2NamespacesNamespaceLogsResponse
    from .get_api_v2namespaces_namespace_logs_response_data_item import GetApiV2NamespacesNamespaceLogsResponseDataItem
    from .get_api_v2namespaces_namespace_logs_response_data_item_activity import (
        GetApiV2NamespacesNamespaceLogsResponseDataItemActivity,
    )
    from .get_api_v2namespaces_namespace_logs_response_data_item_level import (
        GetApiV2NamespacesNamespaceLogsResponseDataItemLevel,
    )
    from .get_api_v2namespaces_namespace_logs_response_data_item_route import (
        GetApiV2NamespacesNamespaceLogsResponseDataItemRoute,
    )
    from .get_api_v2namespaces_namespace_logs_response_data_item_workflow import (
        GetApiV2NamespacesNamespaceLogsResponseDataItemWorkflow,
    )
    from .get_api_v2namespaces_namespace_logs_response_data_item_workflow_status import (
        GetApiV2NamespacesNamespaceLogsResponseDataItemWorkflowStatus,
    )
    from .get_api_v2namespaces_namespace_logs_response_meta import GetApiV2NamespacesNamespaceLogsResponseMeta
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2NamespacesNamespaceLogsResponse": ".get_api_v2namespaces_namespace_logs_response",
    "GetApiV2NamespacesNamespaceLogsResponseDataItem": ".get_api_v2namespaces_namespace_logs_response_data_item",
    "GetApiV2NamespacesNamespaceLogsResponseDataItemActivity": ".get_api_v2namespaces_namespace_logs_response_data_item_activity",
    "GetApiV2NamespacesNamespaceLogsResponseDataItemLevel": ".get_api_v2namespaces_namespace_logs_response_data_item_level",
    "GetApiV2NamespacesNamespaceLogsResponseDataItemRoute": ".get_api_v2namespaces_namespace_logs_response_data_item_route",
    "GetApiV2NamespacesNamespaceLogsResponseDataItemWorkflow": ".get_api_v2namespaces_namespace_logs_response_data_item_workflow",
    "GetApiV2NamespacesNamespaceLogsResponseDataItemWorkflowStatus": ".get_api_v2namespaces_namespace_logs_response_data_item_workflow_status",
    "GetApiV2NamespacesNamespaceLogsResponseMeta": ".get_api_v2namespaces_namespace_logs_response_meta",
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
    "GetApiV2NamespacesNamespaceLogsResponse",
    "GetApiV2NamespacesNamespaceLogsResponseDataItem",
    "GetApiV2NamespacesNamespaceLogsResponseDataItemActivity",
    "GetApiV2NamespacesNamespaceLogsResponseDataItemLevel",
    "GetApiV2NamespacesNamespaceLogsResponseDataItemRoute",
    "GetApiV2NamespacesNamespaceLogsResponseDataItemWorkflow",
    "GetApiV2NamespacesNamespaceLogsResponseDataItemWorkflowStatus",
    "GetApiV2NamespacesNamespaceLogsResponseMeta",
]
