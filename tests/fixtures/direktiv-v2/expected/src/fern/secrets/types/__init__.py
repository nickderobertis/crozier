



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v2namespaces_namespace_secrets_response import GetApiV2NamespacesNamespaceSecretsResponse
    from .get_api_v2namespaces_namespace_secrets_response_data_item import (
        GetApiV2NamespacesNamespaceSecretsResponseDataItem,
    )
    from .get_api_v2namespaces_namespace_secrets_secret_name_response import (
        GetApiV2NamespacesNamespaceSecretsSecretNameResponse,
    )
    from .get_api_v2namespaces_namespace_secrets_secret_name_response_data import (
        GetApiV2NamespacesNamespaceSecretsSecretNameResponseData,
    )
    from .patch_api_v2namespaces_namespace_secrets_secret_name_response import (
        PatchApiV2NamespacesNamespaceSecretsSecretNameResponse,
    )
    from .patch_api_v2namespaces_namespace_secrets_secret_name_response_data import (
        PatchApiV2NamespacesNamespaceSecretsSecretNameResponseData,
    )
    from .post_api_v2namespaces_namespace_secrets_response import PostApiV2NamespacesNamespaceSecretsResponse
    from .post_api_v2namespaces_namespace_secrets_response_data import PostApiV2NamespacesNamespaceSecretsResponseData
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2NamespacesNamespaceSecretsResponse": ".get_api_v2namespaces_namespace_secrets_response",
    "GetApiV2NamespacesNamespaceSecretsResponseDataItem": ".get_api_v2namespaces_namespace_secrets_response_data_item",
    "GetApiV2NamespacesNamespaceSecretsSecretNameResponse": ".get_api_v2namespaces_namespace_secrets_secret_name_response",
    "GetApiV2NamespacesNamespaceSecretsSecretNameResponseData": ".get_api_v2namespaces_namespace_secrets_secret_name_response_data",
    "PatchApiV2NamespacesNamespaceSecretsSecretNameResponse": ".patch_api_v2namespaces_namespace_secrets_secret_name_response",
    "PatchApiV2NamespacesNamespaceSecretsSecretNameResponseData": ".patch_api_v2namespaces_namespace_secrets_secret_name_response_data",
    "PostApiV2NamespacesNamespaceSecretsResponse": ".post_api_v2namespaces_namespace_secrets_response",
    "PostApiV2NamespacesNamespaceSecretsResponseData": ".post_api_v2namespaces_namespace_secrets_response_data",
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
    "GetApiV2NamespacesNamespaceSecretsResponse",
    "GetApiV2NamespacesNamespaceSecretsResponseDataItem",
    "GetApiV2NamespacesNamespaceSecretsSecretNameResponse",
    "GetApiV2NamespacesNamespaceSecretsSecretNameResponseData",
    "PatchApiV2NamespacesNamespaceSecretsSecretNameResponse",
    "PatchApiV2NamespacesNamespaceSecretsSecretNameResponseData",
    "PostApiV2NamespacesNamespaceSecretsResponse",
    "PostApiV2NamespacesNamespaceSecretsResponseData",
]
