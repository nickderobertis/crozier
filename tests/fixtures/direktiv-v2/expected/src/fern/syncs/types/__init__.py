



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v2namespaces_namespace_syncs_response import GetApiV2NamespacesNamespaceSyncsResponse
    from .get_api_v2namespaces_namespace_syncs_response_data_item import (
        GetApiV2NamespacesNamespaceSyncsResponseDataItem,
    )
    from .get_api_v2namespaces_namespace_syncs_response_data_item_status import (
        GetApiV2NamespacesNamespaceSyncsResponseDataItemStatus,
    )
    from .post_api_v2namespaces_namespace_syncs_response import PostApiV2NamespacesNamespaceSyncsResponse
    from .post_api_v2namespaces_namespace_syncs_response_data import PostApiV2NamespacesNamespaceSyncsResponseData
    from .post_api_v2namespaces_namespace_syncs_response_data_status import (
        PostApiV2NamespacesNamespaceSyncsResponseDataStatus,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2NamespacesNamespaceSyncsResponse": ".get_api_v2namespaces_namespace_syncs_response",
    "GetApiV2NamespacesNamespaceSyncsResponseDataItem": ".get_api_v2namespaces_namespace_syncs_response_data_item",
    "GetApiV2NamespacesNamespaceSyncsResponseDataItemStatus": ".get_api_v2namespaces_namespace_syncs_response_data_item_status",
    "PostApiV2NamespacesNamespaceSyncsResponse": ".post_api_v2namespaces_namespace_syncs_response",
    "PostApiV2NamespacesNamespaceSyncsResponseData": ".post_api_v2namespaces_namespace_syncs_response_data",
    "PostApiV2NamespacesNamespaceSyncsResponseDataStatus": ".post_api_v2namespaces_namespace_syncs_response_data_status",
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
    "GetApiV2NamespacesNamespaceSyncsResponse",
    "GetApiV2NamespacesNamespaceSyncsResponseDataItem",
    "GetApiV2NamespacesNamespaceSyncsResponseDataItemStatus",
    "PostApiV2NamespacesNamespaceSyncsResponse",
    "PostApiV2NamespacesNamespaceSyncsResponseData",
    "PostApiV2NamespacesNamespaceSyncsResponseDataStatus",
]
