



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .memory_add_scope import MemoryAddScope
    from .memory_add_type import MemoryAddType
    from .memory_import_scope import MemoryImportScope
    from .memory_ref_scope import MemoryRefScope
    from .memory_settings_change_review import MemorySettingsChangeReview
_dynamic_imports: typing.Dict[str, str] = {
    "MemoryAddScope": ".memory_add_scope",
    "MemoryAddType": ".memory_add_type",
    "MemoryImportScope": ".memory_import_scope",
    "MemoryRefScope": ".memory_ref_scope",
    "MemorySettingsChangeReview": ".memory_settings_change_review",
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


__all__ = ["MemoryAddScope", "MemoryAddType", "MemoryImportScope", "MemoryRefScope", "MemorySettingsChangeReview"]
