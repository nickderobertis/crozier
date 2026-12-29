



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .axis_convention import AxisConvention
    from .capture_session_batch_update import CaptureSessionBatchUpdate
    from .capture_session_create import CaptureSessionCreate
    from .capture_session_manifest import CaptureSessionManifest
    from .capture_session_read import CaptureSessionRead
    from .capture_sessions_expanded import CaptureSessionsExpanded
    from .create_graph_response import CreateGraphResponse
    from .device_type import DeviceType
    from .expanded_capture_session import ExpandedCaptureSession
    from .expanded_reconstruction import ExpandedReconstruction
    from .float3 import Float3
    from .float4 import Float4
    from .get_capture_sessions400response import GetCaptureSessions400Response
    from .get_capture_sessions400response_extra import GetCaptureSessions400ResponseExtra
    from .group_batch_create import GroupBatchCreate
    from .group_batch_update import GroupBatchUpdate
    from .group_create import GroupCreate
    from .group_read import GroupRead
    from .label_type import LabelType
    from .layer_batch_update import LayerBatchUpdate
    from .layer_read import LayerRead
    from .lease_response import LeaseResponse
    from .link_type import LinkType
    from .localization_evaluation_read import LocalizationEvaluationRead
    from .localization_map_batch_update import LocalizationMapBatchUpdate
    from .localization_map_read import LocalizationMapRead
    from .localization_metrics import LocalizationMetrics
    from .map_localization import MapLocalization
    from .node_batch_create import NodeBatchCreate
    from .node_batch_update import NodeBatchUpdate
    from .node_create import NodeCreate
    from .node_read import NodeRead
    from .pinhole_camera_config import PinholeCameraConfig
    from .pinhole_camera_config_orientation import PinholeCameraConfigOrientation
    from .reconstruction_create import ReconstructionCreate
    from .reconstruction_options import ReconstructionOptions
    from .reconstruction_read import ReconstructionRead
    from .reconstruction_status import ReconstructionStatus
    from .rig_camera_config import RigCameraConfig
    from .rig_config import RigConfig
    from .transform import Transform
_dynamic_imports: typing.Dict[str, str] = {
    "AxisConvention": ".axis_convention",
    "CaptureSessionBatchUpdate": ".capture_session_batch_update",
    "CaptureSessionCreate": ".capture_session_create",
    "CaptureSessionManifest": ".capture_session_manifest",
    "CaptureSessionRead": ".capture_session_read",
    "CaptureSessionsExpanded": ".capture_sessions_expanded",
    "CreateGraphResponse": ".create_graph_response",
    "DeviceType": ".device_type",
    "ExpandedCaptureSession": ".expanded_capture_session",
    "ExpandedReconstruction": ".expanded_reconstruction",
    "Float3": ".float3",
    "Float4": ".float4",
    "GetCaptureSessions400Response": ".get_capture_sessions400response",
    "GetCaptureSessions400ResponseExtra": ".get_capture_sessions400response_extra",
    "GroupBatchCreate": ".group_batch_create",
    "GroupBatchUpdate": ".group_batch_update",
    "GroupCreate": ".group_create",
    "GroupRead": ".group_read",
    "LabelType": ".label_type",
    "LayerBatchUpdate": ".layer_batch_update",
    "LayerRead": ".layer_read",
    "LeaseResponse": ".lease_response",
    "LinkType": ".link_type",
    "LocalizationEvaluationRead": ".localization_evaluation_read",
    "LocalizationMapBatchUpdate": ".localization_map_batch_update",
    "LocalizationMapRead": ".localization_map_read",
    "LocalizationMetrics": ".localization_metrics",
    "MapLocalization": ".map_localization",
    "NodeBatchCreate": ".node_batch_create",
    "NodeBatchUpdate": ".node_batch_update",
    "NodeCreate": ".node_create",
    "NodeRead": ".node_read",
    "PinholeCameraConfig": ".pinhole_camera_config",
    "PinholeCameraConfigOrientation": ".pinhole_camera_config_orientation",
    "ReconstructionCreate": ".reconstruction_create",
    "ReconstructionOptions": ".reconstruction_options",
    "ReconstructionRead": ".reconstruction_read",
    "ReconstructionStatus": ".reconstruction_status",
    "RigCameraConfig": ".rig_camera_config",
    "RigConfig": ".rig_config",
    "Transform": ".transform",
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
    "AxisConvention",
    "CaptureSessionBatchUpdate",
    "CaptureSessionCreate",
    "CaptureSessionManifest",
    "CaptureSessionRead",
    "CaptureSessionsExpanded",
    "CreateGraphResponse",
    "DeviceType",
    "ExpandedCaptureSession",
    "ExpandedReconstruction",
    "Float3",
    "Float4",
    "GetCaptureSessions400Response",
    "GetCaptureSessions400ResponseExtra",
    "GroupBatchCreate",
    "GroupBatchUpdate",
    "GroupCreate",
    "GroupRead",
    "LabelType",
    "LayerBatchUpdate",
    "LayerRead",
    "LeaseResponse",
    "LinkType",
    "LocalizationEvaluationRead",
    "LocalizationMapBatchUpdate",
    "LocalizationMapRead",
    "LocalizationMetrics",
    "MapLocalization",
    "NodeBatchCreate",
    "NodeBatchUpdate",
    "NodeCreate",
    "NodeRead",
    "PinholeCameraConfig",
    "PinholeCameraConfigOrientation",
    "ReconstructionCreate",
    "ReconstructionOptions",
    "ReconstructionRead",
    "ReconstructionStatus",
    "RigCameraConfig",
    "RigConfig",
    "Transform",
]
