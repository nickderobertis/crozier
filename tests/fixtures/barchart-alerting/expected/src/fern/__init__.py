



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        Alert,
        Condition,
        ConditionTemplates,
        ConditionTemplatesTrigger,
        InternalServerErrorBody,
        NotFoundErrorBody,
        Operator,
        OperatorDisplay,
        Property,
        Publisher,
        PublisherTiming,
        PublisherType,
        Target,
        Template,
        TemplateCondition,
        TemplateConditionTemplates,
        TemplateConditionTemplatesTrigger,
        Trigger,
        TriggerTriggerAdditionalData,
        TriggerTriggerAdditionalDataData,
        UnauthorizedErrorBody,
    )
    from .errors import InternalServerError, NotFoundError, UnauthorizedError
    from . import alerts, market, modifiers, operators, publishers, system, targets, template, templates, triggers
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .alerts import (
        PostAlertsRequestConditionsItem,
        PostAlertsRequestConditionsItemOperator,
        PostAlertsRequestConditionsItemProperty,
        PostAlertsRequestConditionsItemPropertyTarget,
        PostAlertsRequestPublishersItem,
        PostAlertsRequestPublishersItemType,
    )
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .market import GetAlertMarketConfigurationAlertSystemUserIdResponse
    from .modifiers import GetAlertModifiersResponseItem
    from .publishers import (
        GetAlertPublishersDefaultAlertSystemUserIdResponseItem,
        GetAlertPublishersResponseItem,
        PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdRequestBodyItem,
        PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdResponseItem,
    )
    from .system import GetServerVersionResponse
    from .template import (
        PostTemplatesRequestConditionsItem,
        PostTemplatesRequestConditionsItemOperator,
        PostTemplatesRequestConditionsItemProperty,
    )
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "Alert": ".types",
    "AsyncFernApi": ".client",
    "Condition": ".types",
    "ConditionTemplates": ".types",
    "ConditionTemplatesTrigger": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "GetAlertMarketConfigurationAlertSystemUserIdResponse": ".market",
    "GetAlertModifiersResponseItem": ".modifiers",
    "GetAlertPublishersDefaultAlertSystemUserIdResponseItem": ".publishers",
    "GetAlertPublishersResponseItem": ".publishers",
    "GetServerVersionResponse": ".system",
    "InternalServerError": ".errors",
    "InternalServerErrorBody": ".types",
    "NotFoundError": ".errors",
    "NotFoundErrorBody": ".types",
    "Operator": ".types",
    "OperatorDisplay": ".types",
    "PostAlertsRequestConditionsItem": ".alerts",
    "PostAlertsRequestConditionsItemOperator": ".alerts",
    "PostAlertsRequestConditionsItemProperty": ".alerts",
    "PostAlertsRequestConditionsItemPropertyTarget": ".alerts",
    "PostAlertsRequestPublishersItem": ".alerts",
    "PostAlertsRequestPublishersItemType": ".alerts",
    "PostTemplatesRequestConditionsItem": ".template",
    "PostTemplatesRequestConditionsItemOperator": ".template",
    "PostTemplatesRequestConditionsItemProperty": ".template",
    "Property": ".types",
    "Publisher": ".types",
    "PublisherTiming": ".types",
    "PublisherType": ".types",
    "PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdRequestBodyItem": ".publishers",
    "PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdResponseItem": ".publishers",
    "Target": ".types",
    "Template": ".types",
    "TemplateCondition": ".types",
    "TemplateConditionTemplates": ".types",
    "TemplateConditionTemplatesTrigger": ".types",
    "Trigger": ".types",
    "TriggerTriggerAdditionalData": ".types",
    "TriggerTriggerAdditionalDataData": ".types",
    "UnauthorizedError": ".errors",
    "UnauthorizedErrorBody": ".types",
    "__version__": ".version",
    "alerts": ".alerts",
    "market": ".market",
    "modifiers": ".modifiers",
    "operators": ".operators",
    "publishers": ".publishers",
    "system": ".system",
    "targets": ".targets",
    "template": ".template",
    "templates": ".templates",
    "triggers": ".triggers",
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
    "Alert",
    "AsyncFernApi",
    "Condition",
    "ConditionTemplates",
    "ConditionTemplatesTrigger",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "FernApi",
    "FernApiEnvironment",
    "GetAlertMarketConfigurationAlertSystemUserIdResponse",
    "GetAlertModifiersResponseItem",
    "GetAlertPublishersDefaultAlertSystemUserIdResponseItem",
    "GetAlertPublishersResponseItem",
    "GetServerVersionResponse",
    "InternalServerError",
    "InternalServerErrorBody",
    "NotFoundError",
    "NotFoundErrorBody",
    "Operator",
    "OperatorDisplay",
    "PostAlertsRequestConditionsItem",
    "PostAlertsRequestConditionsItemOperator",
    "PostAlertsRequestConditionsItemProperty",
    "PostAlertsRequestConditionsItemPropertyTarget",
    "PostAlertsRequestPublishersItem",
    "PostAlertsRequestPublishersItemType",
    "PostTemplatesRequestConditionsItem",
    "PostTemplatesRequestConditionsItemOperator",
    "PostTemplatesRequestConditionsItemProperty",
    "Property",
    "Publisher",
    "PublisherTiming",
    "PublisherType",
    "PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdRequestBodyItem",
    "PutAlertPublishersDefaultAlertSystemUserIdPublisherTypeIdResponseItem",
    "Target",
    "Template",
    "TemplateCondition",
    "TemplateConditionTemplates",
    "TemplateConditionTemplatesTrigger",
    "Trigger",
    "TriggerTriggerAdditionalData",
    "TriggerTriggerAdditionalDataData",
    "UnauthorizedError",
    "UnauthorizedErrorBody",
    "__version__",
    "alerts",
    "market",
    "modifiers",
    "operators",
    "publishers",
    "system",
    "targets",
    "template",
    "templates",
    "triggers",
]
