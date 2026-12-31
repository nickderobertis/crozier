



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .post_v2custom_fields_fields_request_choice_options_item import (
        PostV2CustomFieldsFieldsRequestChoiceOptionsItem,
    )
    from .post_v2custom_fields_fields_request_editable import PostV2CustomFieldsFieldsRequestEditable
    from .post_v2custom_fields_fields_request_field_type import PostV2CustomFieldsFieldsRequestFieldType
    from .post_v2custom_fields_fields_request_visible import PostV2CustomFieldsFieldsRequestVisible
_dynamic_imports: typing.Dict[str, str] = {
    "PostV2CustomFieldsFieldsRequestChoiceOptionsItem": ".post_v2custom_fields_fields_request_choice_options_item",
    "PostV2CustomFieldsFieldsRequestEditable": ".post_v2custom_fields_fields_request_editable",
    "PostV2CustomFieldsFieldsRequestFieldType": ".post_v2custom_fields_fields_request_field_type",
    "PostV2CustomFieldsFieldsRequestVisible": ".post_v2custom_fields_fields_request_visible",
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
    "PostV2CustomFieldsFieldsRequestChoiceOptionsItem",
    "PostV2CustomFieldsFieldsRequestEditable",
    "PostV2CustomFieldsFieldsRequestFieldType",
    "PostV2CustomFieldsFieldsRequestVisible",
]
