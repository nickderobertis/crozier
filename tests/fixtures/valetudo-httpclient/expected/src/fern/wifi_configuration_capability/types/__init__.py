



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v2robot_capabilities_wifi_configuration_capability_properties_response import (
        GetApiV2RobotCapabilitiesWifiConfigurationCapabilityPropertiesResponse,
    )
    from .get_api_v2robot_capabilities_wifi_configuration_capability_response import (
        GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponse,
    )
    from .get_api_v2robot_capabilities_wifi_configuration_capability_response_details import (
        GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponseDetails,
    )
    from .get_api_v2robot_capabilities_wifi_configuration_capability_response_details_frequency import (
        GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponseDetailsFrequency,
    )
    from .get_api_v2robot_capabilities_wifi_configuration_capability_response_state import (
        GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponseState,
    )
    from .put_api_v2robot_capabilities_wifi_configuration_capability_request_credentials import (
        PutApiV2RobotCapabilitiesWifiConfigurationCapabilityRequestCredentials,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2RobotCapabilitiesWifiConfigurationCapabilityPropertiesResponse": ".get_api_v2robot_capabilities_wifi_configuration_capability_properties_response",
    "GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponse": ".get_api_v2robot_capabilities_wifi_configuration_capability_response",
    "GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponseDetails": ".get_api_v2robot_capabilities_wifi_configuration_capability_response_details",
    "GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponseDetailsFrequency": ".get_api_v2robot_capabilities_wifi_configuration_capability_response_details_frequency",
    "GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponseState": ".get_api_v2robot_capabilities_wifi_configuration_capability_response_state",
    "PutApiV2RobotCapabilitiesWifiConfigurationCapabilityRequestCredentials": ".put_api_v2robot_capabilities_wifi_configuration_capability_request_credentials",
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
    "GetApiV2RobotCapabilitiesWifiConfigurationCapabilityPropertiesResponse",
    "GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponse",
    "GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponseDetails",
    "GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponseDetailsFrequency",
    "GetApiV2RobotCapabilitiesWifiConfigurationCapabilityResponseState",
    "PutApiV2RobotCapabilitiesWifiConfigurationCapabilityRequestCredentials",
]
