



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        JsonapiErrorObject,
        JsonapiErrorResponse,
        JsonapiErrorSource,
        LockoutPolicy,
        LockoutPolicyRequest,
        LoginResponse,
        MfaToken,
        PaginatedPolicyList,
        PaginatedTotpDeviceListList,
        PatchedPolicyRequest,
        Policy,
        PolicyRequest,
        PolicyRule,
        PolicyRuleCondition,
        PolicyRuleConditionRequest,
        PolicyRuleRequest,
        ResponseAsyncDeletePolicy,
        ResponseAsyncDeleteTotpDeviceCreate,
        ResponseAsyncLockoutPolicy,
        ResponseAsyncLogin,
        ResponseAsyncPolicy,
        ResponseAsyncSessionTimeoutPolicy,
        ResponseAsyncToken,
        ResponseAsyncTokenPair,
        ResponseAsyncTotpDeviceCreate,
        ResponseLockoutPolicy,
        ResponseLogin,
        ResponsePolicy,
        ResponseRetrieveLockoutPolicy,
        ResponseRetrievePolicy,
        ResponseRetrieveSessionTimeoutPolicy,
        ResponseSessionTimeoutPolicy,
        ResponseToken,
        ResponseTokenPair,
        ResponseTotpDeviceCreate,
        SessionTimeoutPolicy,
        SessionTimeoutPolicyRequest,
        StateExecutedResponse,
        StatePendingResponse,
        Token,
        TokenPair,
        TotpDeviceCreate,
        TotpDeviceList,
        TotpVerificationRequest,
        UserLoginMethodResponse,
    )
    from .errors import (
        BadRequestError,
        ForbiddenError,
        MethodNotAllowedError,
        NotAcceptableError,
        NotFoundError,
        TooManyRequestsError,
        UnauthorizedError,
    )
    from . import auth_login, auth_mfa_totp_device, auth_refresh_access_token, auth_revoke
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "ForbiddenError": ".errors",
    "JsonapiErrorObject": ".types",
    "JsonapiErrorResponse": ".types",
    "JsonapiErrorSource": ".types",
    "LockoutPolicy": ".types",
    "LockoutPolicyRequest": ".types",
    "LoginResponse": ".types",
    "MethodNotAllowedError": ".errors",
    "MfaToken": ".types",
    "NotAcceptableError": ".errors",
    "NotFoundError": ".errors",
    "PaginatedPolicyList": ".types",
    "PaginatedTotpDeviceListList": ".types",
    "PatchedPolicyRequest": ".types",
    "Policy": ".types",
    "PolicyRequest": ".types",
    "PolicyRule": ".types",
    "PolicyRuleCondition": ".types",
    "PolicyRuleConditionRequest": ".types",
    "PolicyRuleRequest": ".types",
    "ResponseAsyncDeletePolicy": ".types",
    "ResponseAsyncDeleteTotpDeviceCreate": ".types",
    "ResponseAsyncLockoutPolicy": ".types",
    "ResponseAsyncLogin": ".types",
    "ResponseAsyncPolicy": ".types",
    "ResponseAsyncSessionTimeoutPolicy": ".types",
    "ResponseAsyncToken": ".types",
    "ResponseAsyncTokenPair": ".types",
    "ResponseAsyncTotpDeviceCreate": ".types",
    "ResponseLockoutPolicy": ".types",
    "ResponseLogin": ".types",
    "ResponsePolicy": ".types",
    "ResponseRetrieveLockoutPolicy": ".types",
    "ResponseRetrievePolicy": ".types",
    "ResponseRetrieveSessionTimeoutPolicy": ".types",
    "ResponseSessionTimeoutPolicy": ".types",
    "ResponseToken": ".types",
    "ResponseTokenPair": ".types",
    "ResponseTotpDeviceCreate": ".types",
    "SessionTimeoutPolicy": ".types",
    "SessionTimeoutPolicyRequest": ".types",
    "StateExecutedResponse": ".types",
    "StatePendingResponse": ".types",
    "Token": ".types",
    "TokenPair": ".types",
    "TooManyRequestsError": ".errors",
    "TotpDeviceCreate": ".types",
    "TotpDeviceList": ".types",
    "TotpVerificationRequest": ".types",
    "UnauthorizedError": ".errors",
    "UserLoginMethodResponse": ".types",
    "__version__": ".version",
    "auth_login": ".auth_login",
    "auth_mfa_totp_device": ".auth_mfa_totp_device",
    "auth_refresh_access_token": ".auth_refresh_access_token",
    "auth_revoke": ".auth_revoke",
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
    "BadRequestError",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "FernApi",
    "FernApiEnvironment",
    "ForbiddenError",
    "JsonapiErrorObject",
    "JsonapiErrorResponse",
    "JsonapiErrorSource",
    "LockoutPolicy",
    "LockoutPolicyRequest",
    "LoginResponse",
    "MethodNotAllowedError",
    "MfaToken",
    "NotAcceptableError",
    "NotFoundError",
    "PaginatedPolicyList",
    "PaginatedTotpDeviceListList",
    "PatchedPolicyRequest",
    "Policy",
    "PolicyRequest",
    "PolicyRule",
    "PolicyRuleCondition",
    "PolicyRuleConditionRequest",
    "PolicyRuleRequest",
    "ResponseAsyncDeletePolicy",
    "ResponseAsyncDeleteTotpDeviceCreate",
    "ResponseAsyncLockoutPolicy",
    "ResponseAsyncLogin",
    "ResponseAsyncPolicy",
    "ResponseAsyncSessionTimeoutPolicy",
    "ResponseAsyncToken",
    "ResponseAsyncTokenPair",
    "ResponseAsyncTotpDeviceCreate",
    "ResponseLockoutPolicy",
    "ResponseLogin",
    "ResponsePolicy",
    "ResponseRetrieveLockoutPolicy",
    "ResponseRetrievePolicy",
    "ResponseRetrieveSessionTimeoutPolicy",
    "ResponseSessionTimeoutPolicy",
    "ResponseToken",
    "ResponseTokenPair",
    "ResponseTotpDeviceCreate",
    "SessionTimeoutPolicy",
    "SessionTimeoutPolicyRequest",
    "StateExecutedResponse",
    "StatePendingResponse",
    "Token",
    "TokenPair",
    "TooManyRequestsError",
    "TotpDeviceCreate",
    "TotpDeviceList",
    "TotpVerificationRequest",
    "UnauthorizedError",
    "UserLoginMethodResponse",
    "__version__",
    "auth_login",
    "auth_mfa_totp_device",
    "auth_refresh_access_token",
    "auth_revoke",
]
