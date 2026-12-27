



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v1search_request_type import GetApiV1SearchRequestType
    from .get_api_v1search_response import GetApiV1SearchResponse
    from .get_api_v1search_response_data_item import GetApiV1SearchResponseDataItem
    from .get_api_v1search_response_data_item_type import GetApiV1SearchResponseDataItemType
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV1SearchRequestType": ".get_api_v1search_request_type",
    "GetApiV1SearchResponse": ".get_api_v1search_response",
    "GetApiV1SearchResponseDataItem": ".get_api_v1search_response_data_item",
    "GetApiV1SearchResponseDataItemType": ".get_api_v1search_response_data_item_type",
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
    "GetApiV1SearchRequestType",
    "GetApiV1SearchResponse",
    "GetApiV1SearchResponseDataItem",
    "GetApiV1SearchResponseDataItemType",
]
