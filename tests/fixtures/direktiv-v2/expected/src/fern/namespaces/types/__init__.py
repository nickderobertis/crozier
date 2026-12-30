



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v2namespaces_namespace_response import GetApiV2NamespacesNamespaceResponse
    from .get_api_v2namespaces_namespace_response_data import GetApiV2NamespacesNamespaceResponseData
    from .get_api_v2namespaces_namespace_response_data_mirror import GetApiV2NamespacesNamespaceResponseDataMirror
    from .get_api_v2namespaces_namespace_response_data_mirror_auth_type import (
        GetApiV2NamespacesNamespaceResponseDataMirrorAuthType,
    )
    from .get_api_v2namespaces_response import GetApiV2NamespacesResponse
    from .get_api_v2namespaces_response_data_item import GetApiV2NamespacesResponseDataItem
    from .get_api_v2namespaces_response_data_item_mirror import GetApiV2NamespacesResponseDataItemMirror
    from .get_api_v2namespaces_response_data_item_mirror_auth_type import (
        GetApiV2NamespacesResponseDataItemMirrorAuthType,
    )
    from .patch_api_v2namespaces_namespace_request_mirror import PatchApiV2NamespacesNamespaceRequestMirror
    from .patch_api_v2namespaces_namespace_request_mirror_auth_type import (
        PatchApiV2NamespacesNamespaceRequestMirrorAuthType,
    )
    from .patch_api_v2namespaces_namespace_response import PatchApiV2NamespacesNamespaceResponse
    from .patch_api_v2namespaces_namespace_response_data import PatchApiV2NamespacesNamespaceResponseData
    from .patch_api_v2namespaces_namespace_response_data_mirror import PatchApiV2NamespacesNamespaceResponseDataMirror
    from .patch_api_v2namespaces_namespace_response_data_mirror_auth_type import (
        PatchApiV2NamespacesNamespaceResponseDataMirrorAuthType,
    )
    from .post_api_v2namespaces_request_mirror import PostApiV2NamespacesRequestMirror
    from .post_api_v2namespaces_request_mirror_auth_type import PostApiV2NamespacesRequestMirrorAuthType
    from .post_api_v2namespaces_response import PostApiV2NamespacesResponse
    from .post_api_v2namespaces_response_data import PostApiV2NamespacesResponseData
    from .post_api_v2namespaces_response_data_mirror import PostApiV2NamespacesResponseDataMirror
    from .post_api_v2namespaces_response_data_mirror_auth_type import PostApiV2NamespacesResponseDataMirrorAuthType
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2NamespacesNamespaceResponse": ".get_api_v2namespaces_namespace_response",
    "GetApiV2NamespacesNamespaceResponseData": ".get_api_v2namespaces_namespace_response_data",
    "GetApiV2NamespacesNamespaceResponseDataMirror": ".get_api_v2namespaces_namespace_response_data_mirror",
    "GetApiV2NamespacesNamespaceResponseDataMirrorAuthType": ".get_api_v2namespaces_namespace_response_data_mirror_auth_type",
    "GetApiV2NamespacesResponse": ".get_api_v2namespaces_response",
    "GetApiV2NamespacesResponseDataItem": ".get_api_v2namespaces_response_data_item",
    "GetApiV2NamespacesResponseDataItemMirror": ".get_api_v2namespaces_response_data_item_mirror",
    "GetApiV2NamespacesResponseDataItemMirrorAuthType": ".get_api_v2namespaces_response_data_item_mirror_auth_type",
    "PatchApiV2NamespacesNamespaceRequestMirror": ".patch_api_v2namespaces_namespace_request_mirror",
    "PatchApiV2NamespacesNamespaceRequestMirrorAuthType": ".patch_api_v2namespaces_namespace_request_mirror_auth_type",
    "PatchApiV2NamespacesNamespaceResponse": ".patch_api_v2namespaces_namespace_response",
    "PatchApiV2NamespacesNamespaceResponseData": ".patch_api_v2namespaces_namespace_response_data",
    "PatchApiV2NamespacesNamespaceResponseDataMirror": ".patch_api_v2namespaces_namespace_response_data_mirror",
    "PatchApiV2NamespacesNamespaceResponseDataMirrorAuthType": ".patch_api_v2namespaces_namespace_response_data_mirror_auth_type",
    "PostApiV2NamespacesRequestMirror": ".post_api_v2namespaces_request_mirror",
    "PostApiV2NamespacesRequestMirrorAuthType": ".post_api_v2namespaces_request_mirror_auth_type",
    "PostApiV2NamespacesResponse": ".post_api_v2namespaces_response",
    "PostApiV2NamespacesResponseData": ".post_api_v2namespaces_response_data",
    "PostApiV2NamespacesResponseDataMirror": ".post_api_v2namespaces_response_data_mirror",
    "PostApiV2NamespacesResponseDataMirrorAuthType": ".post_api_v2namespaces_response_data_mirror_auth_type",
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
    "GetApiV2NamespacesNamespaceResponse",
    "GetApiV2NamespacesNamespaceResponseData",
    "GetApiV2NamespacesNamespaceResponseDataMirror",
    "GetApiV2NamespacesNamespaceResponseDataMirrorAuthType",
    "GetApiV2NamespacesResponse",
    "GetApiV2NamespacesResponseDataItem",
    "GetApiV2NamespacesResponseDataItemMirror",
    "GetApiV2NamespacesResponseDataItemMirrorAuthType",
    "PatchApiV2NamespacesNamespaceRequestMirror",
    "PatchApiV2NamespacesNamespaceRequestMirrorAuthType",
    "PatchApiV2NamespacesNamespaceResponse",
    "PatchApiV2NamespacesNamespaceResponseData",
    "PatchApiV2NamespacesNamespaceResponseDataMirror",
    "PatchApiV2NamespacesNamespaceResponseDataMirrorAuthType",
    "PostApiV2NamespacesRequestMirror",
    "PostApiV2NamespacesRequestMirrorAuthType",
    "PostApiV2NamespacesResponse",
    "PostApiV2NamespacesResponseData",
    "PostApiV2NamespacesResponseDataMirror",
    "PostApiV2NamespacesResponseDataMirrorAuthType",
]
