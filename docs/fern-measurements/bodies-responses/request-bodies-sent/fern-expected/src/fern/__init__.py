



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        Beacon,
        BeaconLens,
        BeaconSignal,
        Beacon_Flashing,
        Beacon_Steady,
        FlashingBeacon,
        LabelMap,
        Lamp,
        Receipt,
        SteadyBeacon,
        StoredLamp,
    )
    from . import archives, batches, beacons, forms, lamps, limits, notices, pictures
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .forms import IssueGrantRequest, IssueGrantRequestCode, IssueGrantRequestRenewal
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "Beacon": ".types",
    "BeaconLens": ".types",
    "BeaconSignal": ".types",
    "Beacon_Flashing": ".types",
    "Beacon_Steady": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "FernApi": ".client",
    "FlashingBeacon": ".types",
    "IssueGrantRequest": ".forms",
    "IssueGrantRequestCode": ".forms",
    "IssueGrantRequestRenewal": ".forms",
    "LabelMap": ".types",
    "Lamp": ".types",
    "Receipt": ".types",
    "SteadyBeacon": ".types",
    "StoredLamp": ".types",
    "__version__": ".version",
    "archives": ".archives",
    "batches": ".batches",
    "beacons": ".beacons",
    "forms": ".forms",
    "lamps": ".lamps",
    "limits": ".limits",
    "notices": ".notices",
    "pictures": ".pictures",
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
    "Beacon",
    "BeaconLens",
    "BeaconSignal",
    "Beacon_Flashing",
    "Beacon_Steady",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "FernApi",
    "FlashingBeacon",
    "IssueGrantRequest",
    "IssueGrantRequestCode",
    "IssueGrantRequestRenewal",
    "LabelMap",
    "Lamp",
    "Receipt",
    "SteadyBeacon",
    "StoredLamp",
    "__version__",
    "archives",
    "batches",
    "beacons",
    "forms",
    "lamps",
    "limits",
    "notices",
    "pictures",
]
