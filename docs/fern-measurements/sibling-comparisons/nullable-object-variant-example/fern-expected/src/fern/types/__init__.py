



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .feature_type import FeatureType
    from .geometry import Geometry, Geometry_LineString, Geometry_Point
    from .line import Line
    from .point import Point
    from .point_type import PointType
_dynamic_imports: typing.Dict[str, str] = {
    "FeatureType": ".feature_type",
    "Geometry": ".geometry",
    "Geometry_LineString": ".geometry",
    "Geometry_Point": ".geometry",
    "Line": ".line",
    "Point": ".point",
    "PointType": ".point_type",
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


__all__ = ["FeatureType", "Geometry", "Geometry_LineString", "Geometry_Point", "Line", "Point", "PointType"]
