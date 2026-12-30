



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .post_v1core_custom_tables_id_fields_request_custom_field import (
        PostV1CoreCustomTablesIdFieldsRequestCustomField,
    )
    from .post_v1core_custom_tables_id_fields_request_custom_field_choice_options import (
        PostV1CoreCustomTablesIdFieldsRequestCustomFieldChoiceOptions,
    )
    from .post_v1core_custom_tables_id_values_employee_id_request_table_values_item import (
        PostV1CoreCustomTablesIdValuesEmployeeIdRequestTableValuesItem,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "PostV1CoreCustomTablesIdFieldsRequestCustomField": ".post_v1core_custom_tables_id_fields_request_custom_field",
    "PostV1CoreCustomTablesIdFieldsRequestCustomFieldChoiceOptions": ".post_v1core_custom_tables_id_fields_request_custom_field_choice_options",
    "PostV1CoreCustomTablesIdValuesEmployeeIdRequestTableValuesItem": ".post_v1core_custom_tables_id_values_employee_id_request_table_values_item",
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
    "PostV1CoreCustomTablesIdFieldsRequestCustomField",
    "PostV1CoreCustomTablesIdFieldsRequestCustomFieldChoiceOptions",
    "PostV1CoreCustomTablesIdValuesEmployeeIdRequestTableValuesItem",
]
