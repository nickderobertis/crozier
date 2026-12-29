



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .action_response import ActionResponse
    from .device import Device
    from .device_attribute import DeviceAttribute
    from .device_attribute_value import DeviceAttributeValue
    from .edit_mood import EditMood
    from .error_response import ErrorResponse
    from .generic_object import GenericObject
    from .group import Group
    from .home import Home
    from .home_list import HomeList
    from .home_summary import HomeSummary
    from .measurement_response import MeasurementResponse
    from .mood import Mood
    from .room import Room
_dynamic_imports: typing.Dict[str, str] = {
    "ActionResponse": ".action_response",
    "Device": ".device",
    "DeviceAttribute": ".device_attribute",
    "DeviceAttributeValue": ".device_attribute_value",
    "EditMood": ".edit_mood",
    "ErrorResponse": ".error_response",
    "GenericObject": ".generic_object",
    "Group": ".group",
    "Home": ".home",
    "HomeList": ".home_list",
    "HomeSummary": ".home_summary",
    "MeasurementResponse": ".measurement_response",
    "Mood": ".mood",
    "Room": ".room",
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
    "Device",
    "DeviceAttribute",
    "DeviceAttributeValue",
    "EditMood",
    "ErrorResponse",
    "GenericObject",
    "Group",
    "Home",
    "HomeList",
    "HomeSummary",
    "MeasurementResponse",
    "Mood",
    "Room",
]
