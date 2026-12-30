



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .email_sms_templates_get_template_details_request_template_type import (
        EmailSmsTemplatesGetTemplateDetailsRequestTemplateType,
    )
    from .email_sms_templates_list_sorted_by_position_request_template_type import (
        EmailSmsTemplatesListSortedByPositionRequestTemplateType,
    )
    from .email_sms_templates_revert_template_request_template_type import (
        EmailSmsTemplatesRevertTemplateRequestTemplateType,
    )
    from .email_sms_templates_toggle_delivery_by_type_and_slug_request_template_type import (
        EmailSmsTemplatesToggleDeliveryByTypeAndSlugRequestTemplateType,
    )
    from .email_sms_templates_update_template_by_type_and_slug_request_template_type import (
        EmailSmsTemplatesUpdateTemplateByTypeAndSlugRequestTemplateType,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "EmailSmsTemplatesGetTemplateDetailsRequestTemplateType": ".email_sms_templates_get_template_details_request_template_type",
    "EmailSmsTemplatesListSortedByPositionRequestTemplateType": ".email_sms_templates_list_sorted_by_position_request_template_type",
    "EmailSmsTemplatesRevertTemplateRequestTemplateType": ".email_sms_templates_revert_template_request_template_type",
    "EmailSmsTemplatesToggleDeliveryByTypeAndSlugRequestTemplateType": ".email_sms_templates_toggle_delivery_by_type_and_slug_request_template_type",
    "EmailSmsTemplatesUpdateTemplateByTypeAndSlugRequestTemplateType": ".email_sms_templates_update_template_by_type_and_slug_request_template_type",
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
    "EmailSmsTemplatesGetTemplateDetailsRequestTemplateType",
    "EmailSmsTemplatesListSortedByPositionRequestTemplateType",
    "EmailSmsTemplatesRevertTemplateRequestTemplateType",
    "EmailSmsTemplatesToggleDeliveryByTypeAndSlugRequestTemplateType",
    "EmailSmsTemplatesUpdateTemplateByTypeAndSlugRequestTemplateType",
]
