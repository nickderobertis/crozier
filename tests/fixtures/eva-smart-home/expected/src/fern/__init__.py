



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        ActionResponse,
        Device,
        DeviceAttribute,
        DeviceAttributeValue,
        EditMood,
        ErrorResponse,
        GenericObject,
        Group,
        Home,
        HomeList,
        HomeSummary,
        MeasurementResponse,
        Mood,
        Room,
    )
    from . import devices, features, gateway, homes, moods, notifications, rooms_and_groups, rules, support, users
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "ActionResponse": ".types",
    "AsyncFernApi": ".client",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "Device": ".types",
    "DeviceAttribute": ".types",
    "DeviceAttributeValue": ".types",
    "EditMood": ".types",
    "ErrorResponse": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "GenericObject": ".types",
    "Group": ".types",
    "Home": ".types",
    "HomeList": ".types",
    "HomeSummary": ".types",
    "MeasurementResponse": ".types",
    "Mood": ".types",
    "Room": ".types",
    "__version__": ".version",
    "devices": ".devices",
    "features": ".features",
    "gateway": ".gateway",
    "homes": ".homes",
    "moods": ".moods",
    "notifications": ".notifications",
    "rooms_and_groups": ".rooms_and_groups",
    "rules": ".rules",
    "support": ".support",
    "users": ".users",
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
    "ActionResponse",
    "AsyncFernApi",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "Device",
    "DeviceAttribute",
    "DeviceAttributeValue",
    "EditMood",
    "ErrorResponse",
    "FernApi",
    "FernApiEnvironment",
    "GenericObject",
    "Group",
    "Home",
    "HomeList",
    "HomeSummary",
    "MeasurementResponse",
    "Mood",
    "Room",
    "__version__",
    "devices",
    "features",
    "gateway",
    "homes",
    "moods",
    "notifications",
    "rooms_and_groups",
    "rules",
    "support",
    "users",
]
