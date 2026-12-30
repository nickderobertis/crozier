



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .read_acl_policy_response import ReadAclPolicyResponse
    from .read_acl_policy_response_data import ReadAclPolicyResponseData
    from .read_auth_method_response import ReadAuthMethodResponse
    from .read_auth_method_response_data import ReadAuthMethodResponseData
    from .secrets_engine_config_response import SecretsEngineConfigResponse
    from .secrets_engine_config_response_data import SecretsEngineConfigResponseData
    from .secrets_engine_config_response_data_config import SecretsEngineConfigResponseDataConfig
    from .secrets_engine_config_response_data_config_zero import SecretsEngineConfigResponseDataConfigZero
    from .secrets_engine_config_response_data_config_zero_default_lease_ttl import (
        SecretsEngineConfigResponseDataConfigZeroDefaultLeaseTtl,
    )
    from .vault_api_response import VaultApiResponse
    from .vault_auth_response import VaultAuthResponse
    from .vault_auth_response_auth import VaultAuthResponseAuth
    from .vault_auth_response_auth_token_type import VaultAuthResponseAuthTokenType
    from .vault_errors_response_body import VaultErrorsResponseBody
    from .vault_wrapped_response import VaultWrappedResponse
    from .vault_wrapped_response_wrap_info import VaultWrappedResponseWrapInfo
_dynamic_imports: typing.Dict[str, str] = {
    "ReadAclPolicyResponse": ".read_acl_policy_response",
    "ReadAclPolicyResponseData": ".read_acl_policy_response_data",
    "ReadAuthMethodResponse": ".read_auth_method_response",
    "ReadAuthMethodResponseData": ".read_auth_method_response_data",
    "SecretsEngineConfigResponse": ".secrets_engine_config_response",
    "SecretsEngineConfigResponseData": ".secrets_engine_config_response_data",
    "SecretsEngineConfigResponseDataConfig": ".secrets_engine_config_response_data_config",
    "SecretsEngineConfigResponseDataConfigZero": ".secrets_engine_config_response_data_config_zero",
    "SecretsEngineConfigResponseDataConfigZeroDefaultLeaseTtl": ".secrets_engine_config_response_data_config_zero_default_lease_ttl",
    "VaultApiResponse": ".vault_api_response",
    "VaultAuthResponse": ".vault_auth_response",
    "VaultAuthResponseAuth": ".vault_auth_response_auth",
    "VaultAuthResponseAuthTokenType": ".vault_auth_response_auth_token_type",
    "VaultErrorsResponseBody": ".vault_errors_response_body",
    "VaultWrappedResponse": ".vault_wrapped_response",
    "VaultWrappedResponseWrapInfo": ".vault_wrapped_response_wrap_info",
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
]
