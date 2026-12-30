



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v2robot_capabilities_consumable_monitoring_capability_properties_response import (
        GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityPropertiesResponse,
    )
    from .get_api_v2robot_capabilities_consumable_monitoring_capability_properties_response_available_consumables_item import (
        GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityPropertiesResponseAvailableConsumablesItem,
    )
    from .get_api_v2robot_capabilities_consumable_monitoring_capability_response_item import (
        GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityResponseItem,
    )
    from .get_api_v2robot_capabilities_consumable_monitoring_capability_response_item_remaining import (
        GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityResponseItemRemaining,
    )
    from .get_api_v2robot_capabilities_consumable_monitoring_capability_response_item_remaining_unit import (
        GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityResponseItemRemainingUnit,
    )
    from .put_api_v2robot_capabilities_consumable_monitoring_capability_type_request_action import (
        PutApiV2RobotCapabilitiesConsumableMonitoringCapabilityTypeRequestAction,
    )
    from .put_api_v2robot_capabilities_consumable_monitoring_capability_type_sub_type_request_action import (
        PutApiV2RobotCapabilitiesConsumableMonitoringCapabilityTypeSubTypeRequestAction,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityPropertiesResponse": ".get_api_v2robot_capabilities_consumable_monitoring_capability_properties_response",
    "GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityPropertiesResponseAvailableConsumablesItem": ".get_api_v2robot_capabilities_consumable_monitoring_capability_properties_response_available_consumables_item",
    "GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityResponseItem": ".get_api_v2robot_capabilities_consumable_monitoring_capability_response_item",
    "GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityResponseItemRemaining": ".get_api_v2robot_capabilities_consumable_monitoring_capability_response_item_remaining",
    "GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityResponseItemRemainingUnit": ".get_api_v2robot_capabilities_consumable_monitoring_capability_response_item_remaining_unit",
    "PutApiV2RobotCapabilitiesConsumableMonitoringCapabilityTypeRequestAction": ".put_api_v2robot_capabilities_consumable_monitoring_capability_type_request_action",
    "PutApiV2RobotCapabilitiesConsumableMonitoringCapabilityTypeSubTypeRequestAction": ".put_api_v2robot_capabilities_consumable_monitoring_capability_type_sub_type_request_action",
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
    "GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityPropertiesResponse",
    "GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityPropertiesResponseAvailableConsumablesItem",
    "GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityResponseItem",
    "GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityResponseItemRemaining",
    "GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityResponseItemRemainingUnit",
    "PutApiV2RobotCapabilitiesConsumableMonitoringCapabilityTypeRequestAction",
    "PutApiV2RobotCapabilitiesConsumableMonitoringCapabilityTypeSubTypeRequestAction",
]
