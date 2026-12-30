



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .advanced_throttle_policy import AdvancedThrottlePolicy
    from .advanced_throttle_policy_info import AdvancedThrottlePolicyInfo
    from .advanced_throttle_policy_list import AdvancedThrottlePolicyList
    from .application_throttle_policy import ApplicationThrottlePolicy
    from .application_throttle_policy_list import ApplicationThrottlePolicyList
    from .bandwidth_limit import BandwidthLimit
    from .blocking_condition import BlockingCondition
    from .blocking_condition_list import BlockingConditionList
    from .conditional_group import ConditionalGroup
    from .custom_attribute import CustomAttribute
    from .custom_rule import CustomRule
    from .custom_rule_list import CustomRuleList
    from .error import Error
    from .error_list_item import ErrorListItem
    from .header_condition import HeaderCondition
    from .ip_condition import IpCondition
    from .ip_condition_ip_condition_type import IpConditionIpConditionType
    from .jwt_claims_condition import JwtClaimsCondition
    from .mediation import Mediation
    from .mediation_info import MediationInfo
    from .mediation_info_type import MediationInfoType
    from .mediation_list import MediationList
    from .mediation_type import MediationType
    from .query_parameter_condition import QueryParameterCondition
    from .request_count_limit import RequestCountLimit
    from .subscription_throttle_policy import SubscriptionThrottlePolicy
    from .subscription_throttle_policy_list import SubscriptionThrottlePolicyList
    from .throttle_condition import ThrottleCondition
    from .throttle_condition_type import ThrottleConditionType
    from .throttle_limit import ThrottleLimit
    from .throttle_limit_type import ThrottleLimitType
    from .throttle_policy import ThrottlePolicy
_dynamic_imports: typing.Dict[str, str] = {
    "AdvancedThrottlePolicy": ".advanced_throttle_policy",
    "AdvancedThrottlePolicyInfo": ".advanced_throttle_policy_info",
    "AdvancedThrottlePolicyList": ".advanced_throttle_policy_list",
    "ApplicationThrottlePolicy": ".application_throttle_policy",
    "ApplicationThrottlePolicyList": ".application_throttle_policy_list",
    "BandwidthLimit": ".bandwidth_limit",
    "BlockingCondition": ".blocking_condition",
    "BlockingConditionList": ".blocking_condition_list",
    "ConditionalGroup": ".conditional_group",
    "CustomAttribute": ".custom_attribute",
    "CustomRule": ".custom_rule",
    "CustomRuleList": ".custom_rule_list",
    "Error": ".error",
    "ErrorListItem": ".error_list_item",
    "HeaderCondition": ".header_condition",
    "IpCondition": ".ip_condition",
    "IpConditionIpConditionType": ".ip_condition_ip_condition_type",
    "JwtClaimsCondition": ".jwt_claims_condition",
    "Mediation": ".mediation",
    "MediationInfo": ".mediation_info",
    "MediationInfoType": ".mediation_info_type",
    "MediationList": ".mediation_list",
    "MediationType": ".mediation_type",
    "QueryParameterCondition": ".query_parameter_condition",
    "RequestCountLimit": ".request_count_limit",
    "SubscriptionThrottlePolicy": ".subscription_throttle_policy",
    "SubscriptionThrottlePolicyList": ".subscription_throttle_policy_list",
    "ThrottleCondition": ".throttle_condition",
    "ThrottleConditionType": ".throttle_condition_type",
    "ThrottleLimit": ".throttle_limit",
    "ThrottleLimitType": ".throttle_limit_type",
    "ThrottlePolicy": ".throttle_policy",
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
    "AdvancedThrottlePolicy",
    "AdvancedThrottlePolicyInfo",
    "AdvancedThrottlePolicyList",
    "ApplicationThrottlePolicy",
    "ApplicationThrottlePolicyList",
    "BandwidthLimit",
    "BlockingCondition",
    "BlockingConditionList",
    "ConditionalGroup",
    "CustomAttribute",
    "CustomRule",
    "CustomRuleList",
    "Error",
    "ErrorListItem",
    "HeaderCondition",
    "IpCondition",
    "IpConditionIpConditionType",
    "JwtClaimsCondition",
    "Mediation",
    "MediationInfo",
    "MediationInfoType",
    "MediationList",
    "MediationType",
    "QueryParameterCondition",
    "RequestCountLimit",
    "SubscriptionThrottlePolicy",
    "SubscriptionThrottlePolicyList",
    "ThrottleCondition",
    "ThrottleConditionType",
    "ThrottleLimit",
    "ThrottleLimitType",
    "ThrottlePolicy",
]
