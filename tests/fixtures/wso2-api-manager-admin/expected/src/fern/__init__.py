



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        AdvancedThrottlePolicy,
        AdvancedThrottlePolicyInfo,
        AdvancedThrottlePolicyList,
        ApplicationThrottlePolicy,
        ApplicationThrottlePolicyList,
        BandwidthLimit,
        BlockingCondition,
        BlockingConditionList,
        ConditionalGroup,
        CustomAttribute,
        CustomRule,
        CustomRuleList,
        Error,
        ErrorListItem,
        HeaderCondition,
        IpCondition,
        IpConditionIpConditionType,
        JwtClaimsCondition,
        Mediation,
        MediationInfo,
        MediationInfoType,
        MediationList,
        MediationType,
        QueryParameterCondition,
        RequestCountLimit,
        SubscriptionThrottlePolicy,
        SubscriptionThrottlePolicyList,
        ThrottleCondition,
        ThrottleConditionType,
        ThrottleLimit,
        ThrottleLimitType,
        ThrottlePolicy,
    )
    from .errors import (
        BadRequestError,
        ForbiddenError,
        NotAcceptableError,
        NotFoundError,
        PreconditionFailedError,
        UnsupportedMediaTypeError,
    )
    from . import (
        advanced_policies,
        api_collection,
        application_policies,
        blacklist,
        custom_rules,
        mediation_individual,
        mediation_policy,
        subscription_policies,
    )
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AdvancedThrottlePolicy": ".types",
    "AdvancedThrottlePolicyInfo": ".types",
    "AdvancedThrottlePolicyList": ".types",
    "ApplicationThrottlePolicy": ".types",
    "ApplicationThrottlePolicyList": ".types",
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "BandwidthLimit": ".types",
    "BlockingCondition": ".types",
    "BlockingConditionList": ".types",
    "ConditionalGroup": ".types",
    "CustomAttribute": ".types",
    "CustomRule": ".types",
    "CustomRuleList": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "Error": ".types",
    "ErrorListItem": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "ForbiddenError": ".errors",
    "HeaderCondition": ".types",
    "IpCondition": ".types",
    "IpConditionIpConditionType": ".types",
    "JwtClaimsCondition": ".types",
    "Mediation": ".types",
    "MediationInfo": ".types",
    "MediationInfoType": ".types",
    "MediationList": ".types",
    "MediationType": ".types",
    "NotAcceptableError": ".errors",
    "NotFoundError": ".errors",
    "PreconditionFailedError": ".errors",
    "QueryParameterCondition": ".types",
    "RequestCountLimit": ".types",
    "SubscriptionThrottlePolicy": ".types",
    "SubscriptionThrottlePolicyList": ".types",
    "ThrottleCondition": ".types",
    "ThrottleConditionType": ".types",
    "ThrottleLimit": ".types",
    "ThrottleLimitType": ".types",
    "ThrottlePolicy": ".types",
    "UnsupportedMediaTypeError": ".errors",
    "__version__": ".version",
    "advanced_policies": ".advanced_policies",
    "api_collection": ".api_collection",
    "application_policies": ".application_policies",
    "blacklist": ".blacklist",
    "custom_rules": ".custom_rules",
    "mediation_individual": ".mediation_individual",
    "mediation_policy": ".mediation_policy",
    "subscription_policies": ".subscription_policies",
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
    "AsyncFernApi",
    "BadRequestError",
    "BandwidthLimit",
    "BlockingCondition",
    "BlockingConditionList",
    "ConditionalGroup",
    "CustomAttribute",
    "CustomRule",
    "CustomRuleList",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "Error",
    "ErrorListItem",
    "FernApi",
    "FernApiEnvironment",
    "ForbiddenError",
    "HeaderCondition",
    "IpCondition",
    "IpConditionIpConditionType",
    "JwtClaimsCondition",
    "Mediation",
    "MediationInfo",
    "MediationInfoType",
    "MediationList",
    "MediationType",
    "NotAcceptableError",
    "NotFoundError",
    "PreconditionFailedError",
    "QueryParameterCondition",
    "RequestCountLimit",
    "SubscriptionThrottlePolicy",
    "SubscriptionThrottlePolicyList",
    "ThrottleCondition",
    "ThrottleConditionType",
    "ThrottleLimit",
    "ThrottleLimitType",
    "ThrottlePolicy",
    "UnsupportedMediaTypeError",
    "__version__",
    "advanced_policies",
    "api_collection",
    "application_policies",
    "blacklist",
    "custom_rules",
    "mediation_individual",
    "mediation_policy",
    "subscription_policies",
]
