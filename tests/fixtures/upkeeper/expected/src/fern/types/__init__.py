



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .base_detail_response import BaseDetailResponse
    from .health_check_response import HealthCheckResponse
    from .health_check_response_status import HealthCheckResponseStatus
    from .http_validation_error import HttpValidationError
    from .json_dict_input import JsonDictInput
    from .json_dict_output import JsonDictOutput
    from .json_value_input import JsonValueInput
    from .json_value_output import JsonValueOutput
    from .log_entry_create_request import LogEntryCreateRequest
    from .log_entry_extra_response import LogEntryExtraResponse
    from .log_entry_response import LogEntryResponse
    from .tag_create_request import TagCreateRequest
    from .tag_response import TagResponse
    from .tracked_item_create_request import TrackedItemCreateRequest
    from .tracked_item_response import TrackedItemResponse
    from .validation_error import ValidationError
    from .validation_error_loc_item import ValidationErrorLocItem
_dynamic_imports: typing.Dict[str, str] = {
    "BaseDetailResponse": ".base_detail_response",
    "HealthCheckResponse": ".health_check_response",
    "HealthCheckResponseStatus": ".health_check_response_status",
    "HttpValidationError": ".http_validation_error",
    "JsonDictInput": ".json_dict_input",
    "JsonDictOutput": ".json_dict_output",
    "JsonValueInput": ".json_value_input",
    "JsonValueOutput": ".json_value_output",
    "LogEntryCreateRequest": ".log_entry_create_request",
    "LogEntryExtraResponse": ".log_entry_extra_response",
    "LogEntryResponse": ".log_entry_response",
    "TagCreateRequest": ".tag_create_request",
    "TagResponse": ".tag_response",
    "TrackedItemCreateRequest": ".tracked_item_create_request",
    "TrackedItemResponse": ".tracked_item_response",
    "ValidationError": ".validation_error",
    "ValidationErrorLocItem": ".validation_error_loc_item",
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
    "BaseDetailResponse",
    "HealthCheckResponse",
    "HealthCheckResponseStatus",
    "HttpValidationError",
    "JsonDictInput",
    "JsonDictOutput",
    "JsonValueInput",
    "JsonValueOutput",
    "LogEntryCreateRequest",
    "LogEntryExtraResponse",
    "LogEntryResponse",
    "TagCreateRequest",
    "TagResponse",
    "TrackedItemCreateRequest",
    "TrackedItemResponse",
    "ValidationError",
    "ValidationErrorLocItem",
]
