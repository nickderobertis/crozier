



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v2namespaces_namespace_files_path_response import GetApiV2NamespacesNamespaceFilesPathResponse
    from .get_api_v2namespaces_namespace_files_path_response_data import (
        GetApiV2NamespacesNamespaceFilesPathResponseData,
    )
    from .patch_api_v2namespaces_namespace_files_path_response import PatchApiV2NamespacesNamespaceFilesPathResponse
    from .post_api_v2namespaces_namespace_files_path_request_type import (
        PostApiV2NamespacesNamespaceFilesPathRequestType,
    )
    from .post_api_v2namespaces_namespace_files_path_response import PostApiV2NamespacesNamespaceFilesPathResponse
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2NamespacesNamespaceFilesPathResponse": ".get_api_v2namespaces_namespace_files_path_response",
    "GetApiV2NamespacesNamespaceFilesPathResponseData": ".get_api_v2namespaces_namespace_files_path_response_data",
    "PatchApiV2NamespacesNamespaceFilesPathResponse": ".patch_api_v2namespaces_namespace_files_path_response",
    "PostApiV2NamespacesNamespaceFilesPathRequestType": ".post_api_v2namespaces_namespace_files_path_request_type",
    "PostApiV2NamespacesNamespaceFilesPathResponse": ".post_api_v2namespaces_namespace_files_path_response",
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
    "GetApiV2NamespacesNamespaceFilesPathResponse",
    "GetApiV2NamespacesNamespaceFilesPathResponseData",
    "PatchApiV2NamespacesNamespaceFilesPathResponse",
    "PostApiV2NamespacesNamespaceFilesPathRequestType",
    "PostApiV2NamespacesNamespaceFilesPathResponse",
]
