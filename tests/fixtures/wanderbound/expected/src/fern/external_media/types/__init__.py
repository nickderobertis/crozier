



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .add_device_request_context import AddDeviceRequestContext
    from .add_google_media_response_item import (
        AddGoogleMediaResponseItem,
        AddGoogleMediaResponseItem_ImportCompleted,
        AddGoogleMediaResponseItem_ImportFailed,
        AddGoogleMediaResponseItem_ImportInProgress,
    )
    from .google_import_request_context import GoogleImportRequestContext
_dynamic_imports: typing.Dict[str, str] = {
    "AddDeviceRequestContext": ".add_device_request_context",
    "AddGoogleMediaResponseItem": ".add_google_media_response_item",
    "AddGoogleMediaResponseItem_ImportCompleted": ".add_google_media_response_item",
    "AddGoogleMediaResponseItem_ImportFailed": ".add_google_media_response_item",
    "AddGoogleMediaResponseItem_ImportInProgress": ".add_google_media_response_item",
    "GoogleImportRequestContext": ".google_import_request_context",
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
    "AddDeviceRequestContext",
    "AddGoogleMediaResponseItem",
    "AddGoogleMediaResponseItem_ImportCompleted",
    "AddGoogleMediaResponseItem_ImportFailed",
    "AddGoogleMediaResponseItem_ImportInProgress",
    "GoogleImportRequestContext",
]
