



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        ReadAclPolicyResponse,
        ReadAclPolicyResponseData,
        ReadAuthMethodResponse,
        ReadAuthMethodResponseData,
        SecretsEngineConfigResponse,
        SecretsEngineConfigResponseData,
        SecretsEngineConfigResponseDataConfig,
        SecretsEngineConfigResponseDataConfigZero,
        SecretsEngineConfigResponseDataConfigZeroDefaultLeaseTtl,
        VaultApiResponse,
        VaultAuthResponse,
        VaultAuthResponseAuth,
        VaultAuthResponseAuthTokenType,
        VaultErrorsResponseBody,
        VaultWrappedResponse,
        VaultWrappedResponseWrapInfo,
    )
    from . import auth, mounts, policies, wrapping
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
    from .wrapping import LookupResponse, LookupResponseData
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "LookupResponse": ".wrapping",
    "LookupResponseData": ".wrapping",
    "ReadAclPolicyResponse": ".types",
    "ReadAclPolicyResponseData": ".types",
    "ReadAuthMethodResponse": ".types",
    "ReadAuthMethodResponseData": ".types",
    "SecretsEngineConfigResponse": ".types",
    "SecretsEngineConfigResponseData": ".types",
    "SecretsEngineConfigResponseDataConfig": ".types",
    "SecretsEngineConfigResponseDataConfigZero": ".types",
    "SecretsEngineConfigResponseDataConfigZeroDefaultLeaseTtl": ".types",
    "VaultApiResponse": ".types",
    "VaultAuthResponse": ".types",
    "VaultAuthResponseAuth": ".types",
    "VaultAuthResponseAuthTokenType": ".types",
    "VaultErrorsResponseBody": ".types",
    "VaultWrappedResponse": ".types",
    "VaultWrappedResponseWrapInfo": ".types",
    "__version__": ".version",
    "auth": ".auth",
    "mounts": ".mounts",
    "policies": ".policies",
    "wrapping": ".wrapping",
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
    "AsyncFernApi",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "FernApi",
    "FernApiEnvironment",
    "LookupResponse",
    "LookupResponseData",
    "ReadAclPolicyResponse",
    "ReadAclPolicyResponseData",
    "ReadAuthMethodResponse",
    "ReadAuthMethodResponseData",
    "SecretsEngineConfigResponse",
    "SecretsEngineConfigResponseData",
    "SecretsEngineConfigResponseDataConfig",
    "SecretsEngineConfigResponseDataConfigZero",
    "SecretsEngineConfigResponseDataConfigZeroDefaultLeaseTtl",
    "VaultApiResponse",
    "VaultAuthResponse",
    "VaultAuthResponseAuth",
    "VaultAuthResponseAuthTokenType",
    "VaultErrorsResponseBody",
    "VaultWrappedResponse",
    "VaultWrappedResponseWrapInfo",
    "__version__",
    "auth",
    "mounts",
    "policies",
    "wrapping",
]
