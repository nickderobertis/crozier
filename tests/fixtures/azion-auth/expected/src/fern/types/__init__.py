



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .jsonapi_error_object import JsonapiErrorObject
    from .jsonapi_error_response import JsonapiErrorResponse
    from .jsonapi_error_source import JsonapiErrorSource
    from .lockout_policy import LockoutPolicy
    from .lockout_policy_request import LockoutPolicyRequest
    from .login_response import LoginResponse
    from .mfa_token import MfaToken
    from .paginated_policy_list import PaginatedPolicyList
    from .paginated_totp_device_list_list import PaginatedTotpDeviceListList
    from .patched_policy_request import PatchedPolicyRequest
    from .policy import Policy
    from .policy_request import PolicyRequest
    from .policy_rule import PolicyRule
    from .policy_rule_condition import PolicyRuleCondition
    from .policy_rule_condition_request import PolicyRuleConditionRequest
    from .policy_rule_request import PolicyRuleRequest
    from .response_async_delete_policy import ResponseAsyncDeletePolicy
    from .response_async_delete_totp_device_create import ResponseAsyncDeleteTotpDeviceCreate
    from .response_async_lockout_policy import ResponseAsyncLockoutPolicy
    from .response_async_login import ResponseAsyncLogin
    from .response_async_policy import ResponseAsyncPolicy
    from .response_async_session_timeout_policy import ResponseAsyncSessionTimeoutPolicy
    from .response_async_token import ResponseAsyncToken
    from .response_async_token_pair import ResponseAsyncTokenPair
    from .response_async_totp_device_create import ResponseAsyncTotpDeviceCreate
    from .response_lockout_policy import ResponseLockoutPolicy
    from .response_login import ResponseLogin
    from .response_policy import ResponsePolicy
    from .response_retrieve_lockout_policy import ResponseRetrieveLockoutPolicy
    from .response_retrieve_policy import ResponseRetrievePolicy
    from .response_retrieve_session_timeout_policy import ResponseRetrieveSessionTimeoutPolicy
    from .response_session_timeout_policy import ResponseSessionTimeoutPolicy
    from .response_token import ResponseToken
    from .response_token_pair import ResponseTokenPair
    from .response_totp_device_create import ResponseTotpDeviceCreate
    from .session_timeout_policy import SessionTimeoutPolicy
    from .session_timeout_policy_request import SessionTimeoutPolicyRequest
    from .state_executed_response import StateExecutedResponse
    from .state_pending_response import StatePendingResponse
    from .token import Token
    from .token_pair import TokenPair
    from .totp_device_create import TotpDeviceCreate
    from .totp_device_list import TotpDeviceList
    from .totp_verification_request import TotpVerificationRequest
    from .user_login_method_response import UserLoginMethodResponse
_dynamic_imports: typing.Dict[str, str] = {
    "JsonapiErrorObject": ".jsonapi_error_object",
    "JsonapiErrorResponse": ".jsonapi_error_response",
    "JsonapiErrorSource": ".jsonapi_error_source",
    "LockoutPolicy": ".lockout_policy",
    "LockoutPolicyRequest": ".lockout_policy_request",
    "LoginResponse": ".login_response",
    "MfaToken": ".mfa_token",
    "PaginatedPolicyList": ".paginated_policy_list",
    "PaginatedTotpDeviceListList": ".paginated_totp_device_list_list",
    "PatchedPolicyRequest": ".patched_policy_request",
    "Policy": ".policy",
    "PolicyRequest": ".policy_request",
    "PolicyRule": ".policy_rule",
    "PolicyRuleCondition": ".policy_rule_condition",
    "PolicyRuleConditionRequest": ".policy_rule_condition_request",
    "PolicyRuleRequest": ".policy_rule_request",
    "ResponseAsyncDeletePolicy": ".response_async_delete_policy",
    "ResponseAsyncDeleteTotpDeviceCreate": ".response_async_delete_totp_device_create",
    "ResponseAsyncLockoutPolicy": ".response_async_lockout_policy",
    "ResponseAsyncLogin": ".response_async_login",
    "ResponseAsyncPolicy": ".response_async_policy",
    "ResponseAsyncSessionTimeoutPolicy": ".response_async_session_timeout_policy",
    "ResponseAsyncToken": ".response_async_token",
    "ResponseAsyncTokenPair": ".response_async_token_pair",
    "ResponseAsyncTotpDeviceCreate": ".response_async_totp_device_create",
    "ResponseLockoutPolicy": ".response_lockout_policy",
    "ResponseLogin": ".response_login",
    "ResponsePolicy": ".response_policy",
    "ResponseRetrieveLockoutPolicy": ".response_retrieve_lockout_policy",
    "ResponseRetrievePolicy": ".response_retrieve_policy",
    "ResponseRetrieveSessionTimeoutPolicy": ".response_retrieve_session_timeout_policy",
    "ResponseSessionTimeoutPolicy": ".response_session_timeout_policy",
    "ResponseToken": ".response_token",
    "ResponseTokenPair": ".response_token_pair",
    "ResponseTotpDeviceCreate": ".response_totp_device_create",
    "SessionTimeoutPolicy": ".session_timeout_policy",
    "SessionTimeoutPolicyRequest": ".session_timeout_policy_request",
    "StateExecutedResponse": ".state_executed_response",
    "StatePendingResponse": ".state_pending_response",
    "Token": ".token",
    "TokenPair": ".token_pair",
    "TotpDeviceCreate": ".totp_device_create",
    "TotpDeviceList": ".totp_device_list",
    "TotpVerificationRequest": ".totp_verification_request",
    "UserLoginMethodResponse": ".user_login_method_response",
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
    "JsonapiErrorObject",
    "JsonapiErrorResponse",
    "JsonapiErrorSource",
    "LockoutPolicy",
    "LockoutPolicyRequest",
    "LoginResponse",
    "MfaToken",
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
    "TotpDeviceCreate",
    "TotpDeviceList",
    "TotpVerificationRequest",
    "UserLoginMethodResponse",
]
