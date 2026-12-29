



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        GetApiV2NamespacesNamespaceResponse,
        GetApiV2NamespacesNamespaceResponseData,
        GetApiV2NamespacesNamespaceResponseDataMirror,
        GetApiV2NamespacesNamespaceResponseDataMirrorAuthType,
        GetApiV2NamespacesResponse,
        GetApiV2NamespacesResponseDataItem,
        GetApiV2NamespacesResponseDataItemMirror,
        GetApiV2NamespacesResponseDataItemMirrorAuthType,
        PatchApiV2NamespacesNamespaceRequestMirror,
        PatchApiV2NamespacesNamespaceRequestMirrorAuthType,
        PatchApiV2NamespacesNamespaceResponse,
        PatchApiV2NamespacesNamespaceResponseData,
        PatchApiV2NamespacesNamespaceResponseDataMirror,
        PatchApiV2NamespacesNamespaceResponseDataMirrorAuthType,
        PostApiV2NamespacesRequestMirror,
        PostApiV2NamespacesRequestMirrorAuthType,
        PostApiV2NamespacesResponse,
        PostApiV2NamespacesResponseData,
        PostApiV2NamespacesResponseDataMirror,
        PostApiV2NamespacesResponseDataMirrorAuthType,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2NamespacesNamespaceResponse": ".types",
    "GetApiV2NamespacesNamespaceResponseData": ".types",
    "GetApiV2NamespacesNamespaceResponseDataMirror": ".types",
    "GetApiV2NamespacesNamespaceResponseDataMirrorAuthType": ".types",
    "GetApiV2NamespacesResponse": ".types",
    "GetApiV2NamespacesResponseDataItem": ".types",
    "GetApiV2NamespacesResponseDataItemMirror": ".types",
    "GetApiV2NamespacesResponseDataItemMirrorAuthType": ".types",
    "PatchApiV2NamespacesNamespaceRequestMirror": ".types",
    "PatchApiV2NamespacesNamespaceRequestMirrorAuthType": ".types",
    "PatchApiV2NamespacesNamespaceResponse": ".types",
    "PatchApiV2NamespacesNamespaceResponseData": ".types",
    "PatchApiV2NamespacesNamespaceResponseDataMirror": ".types",
    "PatchApiV2NamespacesNamespaceResponseDataMirrorAuthType": ".types",
    "PostApiV2NamespacesRequestMirror": ".types",
    "PostApiV2NamespacesRequestMirrorAuthType": ".types",
    "PostApiV2NamespacesResponse": ".types",
    "PostApiV2NamespacesResponseData": ".types",
    "PostApiV2NamespacesResponseDataMirror": ".types",
    "PostApiV2NamespacesResponseDataMirrorAuthType": ".types",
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
