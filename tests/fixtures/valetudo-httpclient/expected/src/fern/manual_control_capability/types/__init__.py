



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v2robot_capabilities_manual_control_capability_properties_response import (
        GetApiV2RobotCapabilitiesManualControlCapabilityPropertiesResponse,
    )
    from .get_api_v2robot_capabilities_manual_control_capability_properties_response_supported_movement_commands_item import (
        GetApiV2RobotCapabilitiesManualControlCapabilityPropertiesResponseSupportedMovementCommandsItem,
    )
    from .get_api_v2robot_capabilities_manual_control_capability_response import (
        GetApiV2RobotCapabilitiesManualControlCapabilityResponse,
    )
    from .put_api_v2robot_capabilities_manual_control_capability_request_action import (
        PutApiV2RobotCapabilitiesManualControlCapabilityRequestAction,
    )
    from .put_api_v2robot_capabilities_manual_control_capability_request_movement_command import (
        PutApiV2RobotCapabilitiesManualControlCapabilityRequestMovementCommand,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2RobotCapabilitiesManualControlCapabilityPropertiesResponse": ".get_api_v2robot_capabilities_manual_control_capability_properties_response",
    "GetApiV2RobotCapabilitiesManualControlCapabilityPropertiesResponseSupportedMovementCommandsItem": ".get_api_v2robot_capabilities_manual_control_capability_properties_response_supported_movement_commands_item",
    "GetApiV2RobotCapabilitiesManualControlCapabilityResponse": ".get_api_v2robot_capabilities_manual_control_capability_response",
    "PutApiV2RobotCapabilitiesManualControlCapabilityRequestAction": ".put_api_v2robot_capabilities_manual_control_capability_request_action",
    "PutApiV2RobotCapabilitiesManualControlCapabilityRequestMovementCommand": ".put_api_v2robot_capabilities_manual_control_capability_request_movement_command",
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
    "GetApiV2RobotCapabilitiesManualControlCapabilityPropertiesResponse",
    "GetApiV2RobotCapabilitiesManualControlCapabilityPropertiesResponseSupportedMovementCommandsItem",
    "GetApiV2RobotCapabilitiesManualControlCapabilityResponse",
    "PutApiV2RobotCapabilitiesManualControlCapabilityRequestAction",
    "PutApiV2RobotCapabilitiesManualControlCapabilityRequestMovementCommand",
]
