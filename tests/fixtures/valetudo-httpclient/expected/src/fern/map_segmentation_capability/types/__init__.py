



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v2robot_capabilities_map_segmentation_capability_properties_response import (
        GetApiV2RobotCapabilitiesMapSegmentationCapabilityPropertiesResponse,
    )
    from .get_api_v2robot_capabilities_map_segmentation_capability_properties_response_iteration_count import (
        GetApiV2RobotCapabilitiesMapSegmentationCapabilityPropertiesResponseIterationCount,
    )
    from .get_api_v2robot_capabilities_map_segmentation_capability_response_item import (
        GetApiV2RobotCapabilitiesMapSegmentationCapabilityResponseItem,
    )
    from .put_api_v2robot_capabilities_map_segmentation_capability_request_action import (
        PutApiV2RobotCapabilitiesMapSegmentationCapabilityRequestAction,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2RobotCapabilitiesMapSegmentationCapabilityPropertiesResponse": ".get_api_v2robot_capabilities_map_segmentation_capability_properties_response",
    "GetApiV2RobotCapabilitiesMapSegmentationCapabilityPropertiesResponseIterationCount": ".get_api_v2robot_capabilities_map_segmentation_capability_properties_response_iteration_count",
    "GetApiV2RobotCapabilitiesMapSegmentationCapabilityResponseItem": ".get_api_v2robot_capabilities_map_segmentation_capability_response_item",
    "PutApiV2RobotCapabilitiesMapSegmentationCapabilityRequestAction": ".put_api_v2robot_capabilities_map_segmentation_capability_request_action",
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
    "GetApiV2RobotCapabilitiesMapSegmentationCapabilityPropertiesResponse",
    "GetApiV2RobotCapabilitiesMapSegmentationCapabilityPropertiesResponseIterationCount",
    "GetApiV2RobotCapabilitiesMapSegmentationCapabilityResponseItem",
    "PutApiV2RobotCapabilitiesMapSegmentationCapabilityRequestAction",
]
