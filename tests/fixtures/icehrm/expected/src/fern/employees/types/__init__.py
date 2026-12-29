



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .custom_field_create_display import CustomFieldCreateDisplay
    from .custom_field_create_field_options import CustomFieldCreateFieldOptions
    from .custom_field_create_field_options_one_item import CustomFieldCreateFieldOptionsOneItem
    from .custom_field_create_field_type import CustomFieldCreateFieldType
    from .put_employees_id_custom_fields_name_request_value import PutEmployeesIdCustomFieldsNameRequestValue
    from .put_employees_id_custom_fields_name_response import PutEmployeesIdCustomFieldsNameResponse
_dynamic_imports: typing.Dict[str, str] = {
    "CustomFieldCreateDisplay": ".custom_field_create_display",
    "CustomFieldCreateFieldOptions": ".custom_field_create_field_options",
    "CustomFieldCreateFieldOptionsOneItem": ".custom_field_create_field_options_one_item",
    "CustomFieldCreateFieldType": ".custom_field_create_field_type",
    "PutEmployeesIdCustomFieldsNameRequestValue": ".put_employees_id_custom_fields_name_request_value",
    "PutEmployeesIdCustomFieldsNameResponse": ".put_employees_id_custom_fields_name_response",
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
    "CustomFieldCreateDisplay",
    "CustomFieldCreateFieldOptions",
    "CustomFieldCreateFieldOptionsOneItem",
    "CustomFieldCreateFieldType",
    "PutEmployeesIdCustomFieldsNameRequestValue",
    "PutEmployeesIdCustomFieldsNameResponse",
]
