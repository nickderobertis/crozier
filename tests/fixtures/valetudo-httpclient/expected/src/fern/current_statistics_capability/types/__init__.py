



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v2robot_capabilities_current_statistics_capability_properties_response import (
        GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponse,
    )
    from .get_api_v2robot_capabilities_current_statistics_capability_properties_response_available_statistics_item import (
        GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponseAvailableStatisticsItem,
    )
    from .get_api_v2robot_capabilities_current_statistics_capability_response_item import (
        GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItem,
    )
    from .get_api_v2robot_capabilities_current_statistics_capability_response_item_type import (
        GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItemType,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponse": ".get_api_v2robot_capabilities_current_statistics_capability_properties_response",
    "GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponseAvailableStatisticsItem": ".get_api_v2robot_capabilities_current_statistics_capability_properties_response_available_statistics_item",
    "GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItem": ".get_api_v2robot_capabilities_current_statistics_capability_response_item",
    "GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItemType": ".get_api_v2robot_capabilities_current_statistics_capability_response_item_type",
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
    "GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponse",
    "GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponseAvailableStatisticsItem",
    "GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItem",
    "GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItemType",
]
