



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        Crs,
        Crs_Link,
        Crs_Name,
        Feature,
        LinkedCrs,
        LinkedCrsProperties,
        LinkedCrsType,
        NamedCrs,
        NamedCrsProperties,
        NamedCrsType,
        Trs,
        TrsName,
        TrsNameProperties,
        Trs_Link,
        Trs_Name,
    )
    from . import features
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "Crs": ".types",
    "Crs_Link": ".types",
    "Crs_Name": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "Feature": ".types",
    "FernApi": ".client",
    "LinkedCrs": ".types",
    "LinkedCrsProperties": ".types",
    "LinkedCrsType": ".types",
    "NamedCrs": ".types",
    "NamedCrsProperties": ".types",
    "NamedCrsType": ".types",
    "Trs": ".types",
    "TrsName": ".types",
    "TrsNameProperties": ".types",
    "Trs_Link": ".types",
    "Trs_Name": ".types",
    "__version__": ".version",
    "features": ".features",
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
    "AsyncFernApi",
    "Crs",
    "Crs_Link",
    "Crs_Name",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "Feature",
    "FernApi",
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
    "__version__",
    "features",
]
