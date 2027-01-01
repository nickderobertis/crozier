



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_preset_request_filters_item import CreatePresetRequestFiltersItem
    from .create_preset_response import CreatePresetResponse
    from .get_preset_response import GetPresetResponse
    from .get_presets_response import GetPresetsResponse
    from .update_preset_request_filters_item import UpdatePresetRequestFiltersItem
    from .update_preset_response import UpdatePresetResponse
    from .update_presets_request_data import UpdatePresetsRequestData
    from .update_presets_request_data_filters_item import UpdatePresetsRequestDataFiltersItem
    from .update_presets_response import UpdatePresetsResponse
_dynamic_imports: typing.Dict[str, str] = {
    "CreatePresetRequestFiltersItem": ".create_preset_request_filters_item",
    "CreatePresetResponse": ".create_preset_response",
    "GetPresetResponse": ".get_preset_response",
    "GetPresetsResponse": ".get_presets_response",
    "UpdatePresetRequestFiltersItem": ".update_preset_request_filters_item",
    "UpdatePresetResponse": ".update_preset_response",
    "UpdatePresetsRequestData": ".update_presets_request_data",
    "UpdatePresetsRequestDataFiltersItem": ".update_presets_request_data_filters_item",
    "UpdatePresetsResponse": ".update_presets_response",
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
    "CreatePresetRequestFiltersItem",
    "CreatePresetResponse",
    "GetPresetResponse",
    "GetPresetsResponse",
    "UpdatePresetRequestFiltersItem",
    "UpdatePresetResponse",
    "UpdatePresetsRequestData",
    "UpdatePresetsRequestDataFiltersItem",
    "UpdatePresetsResponse",
]
