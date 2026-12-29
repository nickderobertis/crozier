



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .data_source_create_component import DataSourceCreateComponent
    from .data_source_create_custom_metadata_value import DataSourceCreateCustomMetadataValue
    from .data_source_update_component import DataSourceUpdateComponent
    from .data_source_update_custom_metadata_value import DataSourceUpdateCustomMetadataValue
_dynamic_imports: typing.Dict[str, str] = {
    "DataSourceCreateComponent": ".data_source_create_component",
    "DataSourceCreateCustomMetadataValue": ".data_source_create_custom_metadata_value",
    "DataSourceUpdateComponent": ".data_source_update_component",
    "DataSourceUpdateCustomMetadataValue": ".data_source_update_custom_metadata_value",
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
    "DataSourceCreateComponent",
    "DataSourceCreateCustomMetadataValue",
    "DataSourceUpdateComponent",
    "DataSourceUpdateCustomMetadataValue",
]
