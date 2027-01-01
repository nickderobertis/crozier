



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .preview_rule_matches_request_type import PreviewRuleMatchesRequestType
    from .preview_rule_matches_response import PreviewRuleMatchesResponse
    from .preview_rule_matches_response_matches_item import PreviewRuleMatchesResponseMatchesItem
    from .validate_and_test_policy_file_request_body import ValidateAndTestPolicyFileRequestBody
    from .validate_and_test_policy_file_request_body_zero_item import ValidateAndTestPolicyFileRequestBodyZeroItem
    from .validate_and_test_policy_file_request_body_zero_item_src_posture_attrs_value import (
        ValidateAndTestPolicyFileRequestBodyZeroItemSrcPostureAttrsValue,
    )
    from .validate_and_test_policy_file_response import ValidateAndTestPolicyFileResponse
_dynamic_imports: typing.Dict[str, str] = {
    "PreviewRuleMatchesRequestType": ".preview_rule_matches_request_type",
    "PreviewRuleMatchesResponse": ".preview_rule_matches_response",
    "PreviewRuleMatchesResponseMatchesItem": ".preview_rule_matches_response_matches_item",
    "ValidateAndTestPolicyFileRequestBody": ".validate_and_test_policy_file_request_body",
    "ValidateAndTestPolicyFileRequestBodyZeroItem": ".validate_and_test_policy_file_request_body_zero_item",
    "ValidateAndTestPolicyFileRequestBodyZeroItemSrcPostureAttrsValue": ".validate_and_test_policy_file_request_body_zero_item_src_posture_attrs_value",
    "ValidateAndTestPolicyFileResponse": ".validate_and_test_policy_file_response",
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
    "PreviewRuleMatchesRequestType",
    "PreviewRuleMatchesResponse",
    "PreviewRuleMatchesResponseMatchesItem",
    "ValidateAndTestPolicyFileRequestBody",
    "ValidateAndTestPolicyFileRequestBodyZeroItem",
    "ValidateAndTestPolicyFileRequestBodyZeroItemSrcPostureAttrsValue",
    "ValidateAndTestPolicyFileResponse",
]
