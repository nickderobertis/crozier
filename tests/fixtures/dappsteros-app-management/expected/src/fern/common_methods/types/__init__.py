



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .convert_request_type import ConvertRequestType
    from .convert_response import ConvertResponse
    from .get_global_setting_response import GetGlobalSettingResponse
    from .get_global_settings_response import GetGlobalSettingsResponse
    from .update_global_setting_response import UpdateGlobalSettingResponse
_dynamic_imports: typing.Dict[str, str] = {
    "ConvertRequestType": ".convert_request_type",
    "ConvertResponse": ".convert_response",
    "GetGlobalSettingResponse": ".get_global_setting_response",
    "GetGlobalSettingsResponse": ".get_global_settings_response",
    "UpdateGlobalSettingResponse": ".update_global_setting_response",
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
    "ConvertRequestType",
    "ConvertResponse",
    "GetGlobalSettingResponse",
    "GetGlobalSettingsResponse",
    "UpdateGlobalSettingResponse",
]
