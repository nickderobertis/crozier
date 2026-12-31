



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponse,
        GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponseIterationCount,
        GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponseZoneCount,
        PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestAction,
        PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem,
        PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPoints,
        PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPa,
        PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPb,
        PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPc,
        PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPd,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponse": ".types",
    "GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponseIterationCount": ".types",
    "GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponseZoneCount": ".types",
    "PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestAction": ".types",
    "PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem": ".types",
    "PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPoints": ".types",
    "PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPa": ".types",
    "PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPb": ".types",
    "PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPc": ".types",
    "PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPd": ".types",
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
    "GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponse",
    "GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponseIterationCount",
    "GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponseZoneCount",
    "PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestAction",
    "PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem",
    "PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPoints",
    "PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPa",
    "PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPb",
    "PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPc",
    "PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPd",
]
