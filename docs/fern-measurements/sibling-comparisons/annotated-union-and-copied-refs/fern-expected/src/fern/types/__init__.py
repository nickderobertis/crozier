



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .box import Box
    from .data_type import DataType
    from .inner import Inner
    from .kind import Kind
    from .layer import Layer
    from .layer_box import LayerBox
    from .layer_data_type import LayerDataType
    from .layer_kind import LayerKind
    from .layer_properties_schema import LayerPropertiesSchema
    from .layer_properties_schema_type import LayerPropertiesSchemaType
    from .properties_schema import PropertiesSchema
    from .properties_schema_type import PropertiesSchemaType
    from .wrapped import Wrapped
_dynamic_imports: typing.Dict[str, str] = {
    "Box": ".box",
    "DataType": ".data_type",
    "Inner": ".inner",
    "Kind": ".kind",
    "Layer": ".layer",
    "LayerBox": ".layer_box",
    "LayerDataType": ".layer_data_type",
    "LayerKind": ".layer_kind",
    "LayerPropertiesSchema": ".layer_properties_schema",
    "LayerPropertiesSchemaType": ".layer_properties_schema_type",
    "PropertiesSchema": ".properties_schema",
    "PropertiesSchemaType": ".properties_schema_type",
    "Wrapped": ".wrapped",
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
    "Box",
    "DataType",
    "Inner",
    "Kind",
    "Layer",
    "LayerBox",
    "LayerDataType",
    "LayerKind",
    "LayerPropertiesSchema",
    "LayerPropertiesSchemaType",
    "PropertiesSchema",
    "PropertiesSchemaType",
    "Wrapped",
]
