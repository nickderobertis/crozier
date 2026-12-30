



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .put_api_v2robot_capabilities_map_segment_edit_capability_request import (
        PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequest,
        PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequest_JoinSegments,
        PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequest_SplitSegment,
    )
    from .put_api_v2robot_capabilities_map_segment_edit_capability_request_join_segments import (
        PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestJoinSegments,
    )
    from .put_api_v2robot_capabilities_map_segment_edit_capability_request_split_segment import (
        PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegment,
    )
    from .put_api_v2robot_capabilities_map_segment_edit_capability_request_split_segment_pa import (
        PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegmentPa,
    )
    from .put_api_v2robot_capabilities_map_segment_edit_capability_request_split_segment_pb import (
        PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegmentPb,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequest": ".put_api_v2robot_capabilities_map_segment_edit_capability_request",
    "PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestJoinSegments": ".put_api_v2robot_capabilities_map_segment_edit_capability_request_join_segments",
    "PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegment": ".put_api_v2robot_capabilities_map_segment_edit_capability_request_split_segment",
    "PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegmentPa": ".put_api_v2robot_capabilities_map_segment_edit_capability_request_split_segment_pa",
    "PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegmentPb": ".put_api_v2robot_capabilities_map_segment_edit_capability_request_split_segment_pb",
    "PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequest_JoinSegments": ".put_api_v2robot_capabilities_map_segment_edit_capability_request",
    "PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequest_SplitSegment": ".put_api_v2robot_capabilities_map_segment_edit_capability_request",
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
    "PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequest",
    "PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestJoinSegments",
    "PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegment",
    "PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegmentPa",
    "PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegmentPb",
    "PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequest_JoinSegments",
    "PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequest_SplitSegment",
]
