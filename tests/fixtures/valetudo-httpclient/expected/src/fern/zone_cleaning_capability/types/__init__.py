



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v2robot_capabilities_zone_cleaning_capability_properties_response import (
        GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponse,
    )
    from .get_api_v2robot_capabilities_zone_cleaning_capability_properties_response_iteration_count import (
        GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponseIterationCount,
    )
    from .get_api_v2robot_capabilities_zone_cleaning_capability_properties_response_zone_count import (
        GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponseZoneCount,
    )
    from .put_api_v2robot_capabilities_zone_cleaning_capability_request_action import (
        PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestAction,
    )
    from .put_api_v2robot_capabilities_zone_cleaning_capability_request_zones_item import (
        PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem,
    )
    from .put_api_v2robot_capabilities_zone_cleaning_capability_request_zones_item_points import (
        PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPoints,
    )
    from .put_api_v2robot_capabilities_zone_cleaning_capability_request_zones_item_points_pa import (
        PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPa,
    )
    from .put_api_v2robot_capabilities_zone_cleaning_capability_request_zones_item_points_pb import (
        PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPb,
    )
    from .put_api_v2robot_capabilities_zone_cleaning_capability_request_zones_item_points_pc import (
        PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPc,
    )
    from .put_api_v2robot_capabilities_zone_cleaning_capability_request_zones_item_points_pd import (
        PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPd,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponse": ".get_api_v2robot_capabilities_zone_cleaning_capability_properties_response",
    "GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponseIterationCount": ".get_api_v2robot_capabilities_zone_cleaning_capability_properties_response_iteration_count",
    "GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponseZoneCount": ".get_api_v2robot_capabilities_zone_cleaning_capability_properties_response_zone_count",
    "PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestAction": ".put_api_v2robot_capabilities_zone_cleaning_capability_request_action",
    "PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem": ".put_api_v2robot_capabilities_zone_cleaning_capability_request_zones_item",
    "PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPoints": ".put_api_v2robot_capabilities_zone_cleaning_capability_request_zones_item_points",
    "PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPa": ".put_api_v2robot_capabilities_zone_cleaning_capability_request_zones_item_points_pa",
    "PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPb": ".put_api_v2robot_capabilities_zone_cleaning_capability_request_zones_item_points_pb",
    "PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPc": ".put_api_v2robot_capabilities_zone_cleaning_capability_request_zones_item_points_pc",
    "PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPd": ".put_api_v2robot_capabilities_zone_cleaning_capability_request_zones_item_points_pd",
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
