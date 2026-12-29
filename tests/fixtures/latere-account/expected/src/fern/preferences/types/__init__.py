



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .preferences_patch_data import PreferencesPatchData
    from .preferences_patch_instructions import PreferencesPatchInstructions
    from .preferences_patch_network import PreferencesPatchNetwork
    from .preferences_patch_network_mode import PreferencesPatchNetworkMode
    from .preferences_patch_profile import PreferencesPatchProfile
    from .preferences_patch_sharing import PreferencesPatchSharing
    from .preferences_patch_sharing_mode import PreferencesPatchSharingMode
_dynamic_imports: typing.Dict[str, str] = {
    "PreferencesPatchData": ".preferences_patch_data",
    "PreferencesPatchInstructions": ".preferences_patch_instructions",
    "PreferencesPatchNetwork": ".preferences_patch_network",
    "PreferencesPatchNetworkMode": ".preferences_patch_network_mode",
    "PreferencesPatchProfile": ".preferences_patch_profile",
    "PreferencesPatchSharing": ".preferences_patch_sharing",
    "PreferencesPatchSharingMode": ".preferences_patch_sharing_mode",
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
    "PreferencesPatchData",
    "PreferencesPatchInstructions",
    "PreferencesPatchNetwork",
    "PreferencesPatchNetworkMode",
    "PreferencesPatchProfile",
    "PreferencesPatchSharing",
    "PreferencesPatchSharingMode",
]
