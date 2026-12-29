



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v2namespaces_namespace_variables_response import GetApiV2NamespacesNamespaceVariablesResponse
    from .get_api_v2namespaces_namespace_variables_response_data_item import (
        GetApiV2NamespacesNamespaceVariablesResponseDataItem,
    )
    from .get_api_v2namespaces_namespace_variables_variable_id_response import (
        GetApiV2NamespacesNamespaceVariablesVariableIdResponse,
    )
    from .get_api_v2namespaces_namespace_variables_variable_id_response_data import (
        GetApiV2NamespacesNamespaceVariablesVariableIdResponseData,
    )
    from .patch_api_v2namespaces_namespace_variables_variable_id_response import (
        PatchApiV2NamespacesNamespaceVariablesVariableIdResponse,
    )
    from .patch_api_v2namespaces_namespace_variables_variable_id_response_data import (
        PatchApiV2NamespacesNamespaceVariablesVariableIdResponseData,
    )
    from .post_api_v2namespaces_namespace_variables_response import PostApiV2NamespacesNamespaceVariablesResponse
    from .post_api_v2namespaces_namespace_variables_response_data import (
        PostApiV2NamespacesNamespaceVariablesResponseData,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2NamespacesNamespaceVariablesResponse": ".get_api_v2namespaces_namespace_variables_response",
    "GetApiV2NamespacesNamespaceVariablesResponseDataItem": ".get_api_v2namespaces_namespace_variables_response_data_item",
    "GetApiV2NamespacesNamespaceVariablesVariableIdResponse": ".get_api_v2namespaces_namespace_variables_variable_id_response",
    "GetApiV2NamespacesNamespaceVariablesVariableIdResponseData": ".get_api_v2namespaces_namespace_variables_variable_id_response_data",
    "PatchApiV2NamespacesNamespaceVariablesVariableIdResponse": ".patch_api_v2namespaces_namespace_variables_variable_id_response",
    "PatchApiV2NamespacesNamespaceVariablesVariableIdResponseData": ".patch_api_v2namespaces_namespace_variables_variable_id_response_data",
    "PostApiV2NamespacesNamespaceVariablesResponse": ".post_api_v2namespaces_namespace_variables_response",
    "PostApiV2NamespacesNamespaceVariablesResponseData": ".post_api_v2namespaces_namespace_variables_response_data",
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
    "GetApiV2NamespacesNamespaceVariablesResponse",
    "GetApiV2NamespacesNamespaceVariablesResponseDataItem",
    "GetApiV2NamespacesNamespaceVariablesVariableIdResponse",
    "GetApiV2NamespacesNamespaceVariablesVariableIdResponseData",
    "PatchApiV2NamespacesNamespaceVariablesVariableIdResponse",
    "PatchApiV2NamespacesNamespaceVariablesVariableIdResponseData",
    "PostApiV2NamespacesNamespaceVariablesResponse",
    "PostApiV2NamespacesNamespaceVariablesResponseData",
]
