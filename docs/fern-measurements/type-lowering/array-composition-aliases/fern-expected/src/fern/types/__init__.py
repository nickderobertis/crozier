



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .boundary_ring import BoundaryRing
    from .link import Link
    from .links import Links
    from .point import Point
    from .point_array import PointArray
    from .rough_points import RoughPoints
    from .route_line import RouteLine
    from .sketch_line import SketchLine
    from .trail import Trail
_dynamic_imports: typing.Dict[str, str] = {
    "BoundaryRing": ".boundary_ring",
    "Link": ".link",
    "Links": ".links",
    "Point": ".point",
    "PointArray": ".point_array",
    "RoughPoints": ".rough_points",
    "RouteLine": ".route_line",
    "SketchLine": ".sketch_line",
    "Trail": ".trail",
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


__all__ = ["BoundaryRing", "Link", "Links", "Point", "PointArray", "RoughPoints", "RouteLine", "SketchLine", "Trail"]
