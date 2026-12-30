



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .alert import Alert
    from .condition import Condition
    from .condition_templates import ConditionTemplates
    from .condition_templates_trigger import ConditionTemplatesTrigger
    from .internal_server_error_body import InternalServerErrorBody
    from .not_found_error_body import NotFoundErrorBody
    from .operator import Operator
    from .operator_display import OperatorDisplay
    from .property import Property
    from .publisher import Publisher
    from .publisher_timing import PublisherTiming
    from .publisher_type import PublisherType
    from .target import Target
    from .template import Template
    from .template_condition import TemplateCondition
    from .template_condition_templates import TemplateConditionTemplates
    from .template_condition_templates_trigger import TemplateConditionTemplatesTrigger
    from .trigger import Trigger
    from .trigger_trigger_additional_data import TriggerTriggerAdditionalData
    from .trigger_trigger_additional_data_data import TriggerTriggerAdditionalDataData
    from .unauthorized_error_body import UnauthorizedErrorBody
_dynamic_imports: typing.Dict[str, str] = {
    "Alert": ".alert",
    "Condition": ".condition",
    "ConditionTemplates": ".condition_templates",
    "ConditionTemplatesTrigger": ".condition_templates_trigger",
    "InternalServerErrorBody": ".internal_server_error_body",
    "NotFoundErrorBody": ".not_found_error_body",
    "Operator": ".operator",
    "OperatorDisplay": ".operator_display",
    "Property": ".property",
    "Publisher": ".publisher",
    "PublisherTiming": ".publisher_timing",
    "PublisherType": ".publisher_type",
    "Target": ".target",
    "Template": ".template",
    "TemplateCondition": ".template_condition",
    "TemplateConditionTemplates": ".template_condition_templates",
    "TemplateConditionTemplatesTrigger": ".template_condition_templates_trigger",
    "Trigger": ".trigger",
    "TriggerTriggerAdditionalData": ".trigger_trigger_additional_data",
    "TriggerTriggerAdditionalDataData": ".trigger_trigger_additional_data_data",
    "UnauthorizedErrorBody": ".unauthorized_error_body",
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
    "Condition",
    "ConditionTemplates",
    "ConditionTemplatesTrigger",
    "InternalServerErrorBody",
    "NotFoundErrorBody",
    "Operator",
    "OperatorDisplay",
    "Property",
    "Publisher",
    "PublisherTiming",
    "PublisherType",
    "Target",
    "Template",
    "TemplateCondition",
    "TemplateConditionTemplates",
    "TemplateConditionTemplatesTrigger",
    "Trigger",
    "TriggerTriggerAdditionalData",
    "TriggerTriggerAdditionalDataData",
    "UnauthorizedErrorBody",
]
