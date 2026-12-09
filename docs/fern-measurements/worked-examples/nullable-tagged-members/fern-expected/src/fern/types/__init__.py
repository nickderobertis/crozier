



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .crs import Crs, Crs_Link, Crs_Name
    from .feature import Feature
    from .linked_crs import LinkedCrs
    from .linked_crs_properties import LinkedCrsProperties
    from .linked_crs_type import LinkedCrsType
    from .named_crs import NamedCrs
    from .named_crs_properties import NamedCrsProperties
    from .named_crs_type import NamedCrsType
    from .trs import Trs, Trs_Link, Trs_Name
    from .trs_name import TrsName
    from .trs_name_properties import TrsNameProperties
_dynamic_imports: typing.Dict[str, str] = {
    "Crs": ".crs",
    "Crs_Link": ".crs",
    "Crs_Name": ".crs",
    "Feature": ".feature",
    "LinkedCrs": ".linked_crs",
    "LinkedCrsProperties": ".linked_crs_properties",
    "LinkedCrsType": ".linked_crs_type",
    "NamedCrs": ".named_crs",
    "NamedCrsProperties": ".named_crs_properties",
    "NamedCrsType": ".named_crs_type",
    "Trs": ".trs",
    "TrsName": ".trs_name",
    "TrsNameProperties": ".trs_name_properties",
    "Trs_Link": ".trs",
    "Trs_Name": ".trs",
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
    "Crs",
    "Crs_Link",
    "Crs_Name",
    "Feature",
    "LinkedCrs",
    "LinkedCrsProperties",
    "LinkedCrsType",
    "NamedCrs",
    "NamedCrsProperties",
    "NamedCrsType",
    "Trs",
    "TrsName",
    "TrsNameProperties",
    "Trs_Link",
    "Trs_Name",
]
