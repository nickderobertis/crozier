



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        AxisConvention,
        CaptureSessionBatchUpdate,
        CaptureSessionCreate,
        CaptureSessionManifest,
        CaptureSessionRead,
        CaptureSessionsExpanded,
        CreateGraphResponse,
        DeviceType,
        ExpandedCaptureSession,
        ExpandedReconstruction,
        Float3,
        Float4,
        GetCaptureSessions400Response,
        GetCaptureSessions400ResponseExtra,
        GroupBatchCreate,
        GroupBatchUpdate,
        GroupCreate,
        GroupRead,
        LabelType,
        LayerBatchUpdate,
        LayerRead,
        LeaseResponse,
        LinkType,
        LocalizationEvaluationRead,
        LocalizationMapBatchUpdate,
        LocalizationMapRead,
        LocalizationMetrics,
        MapLocalization,
        NodeBatchCreate,
        NodeBatchUpdate,
        NodeCreate,
        NodeRead,
        PinholeCameraConfig,
        PinholeCameraConfigOrientation,
        ReconstructionCreate,
        ReconstructionOptions,
        ReconstructionRead,
        ReconstructionStatus,
        RigCameraConfig,
        RigConfig,
        Transform,
    )
    from .errors import BadRequestError
    from . import default
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "AxisConvention": ".types",
    "BadRequestError": ".errors",
    "CaptureSessionBatchUpdate": ".types",
    "CaptureSessionCreate": ".types",
    "CaptureSessionManifest": ".types",
    "CaptureSessionRead": ".types",
    "CaptureSessionsExpanded": ".types",
    "CreateGraphResponse": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "DeviceType": ".types",
    "ExpandedCaptureSession": ".types",
    "ExpandedReconstruction": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "Float3": ".types",
    "Float4": ".types",
    "GetCaptureSessions400Response": ".types",
    "GetCaptureSessions400ResponseExtra": ".types",
    "GroupBatchCreate": ".types",
    "GroupBatchUpdate": ".types",
    "GroupCreate": ".types",
    "GroupRead": ".types",
    "LabelType": ".types",
    "LayerBatchUpdate": ".types",
    "LayerRead": ".types",
    "LeaseResponse": ".types",
    "LinkType": ".types",
    "LocalizationEvaluationRead": ".types",
    "LocalizationMapBatchUpdate": ".types",
    "LocalizationMapRead": ".types",
    "LocalizationMetrics": ".types",
    "MapLocalization": ".types",
    "NodeBatchCreate": ".types",
    "NodeBatchUpdate": ".types",
    "NodeCreate": ".types",
    "NodeRead": ".types",
    "PinholeCameraConfig": ".types",
    "PinholeCameraConfigOrientation": ".types",
    "ReconstructionCreate": ".types",
    "ReconstructionOptions": ".types",
    "ReconstructionRead": ".types",
    "ReconstructionStatus": ".types",
    "RigCameraConfig": ".types",
    "RigConfig": ".types",
    "Transform": ".types",
    "__version__": ".version",
    "default": ".default",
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
    "AsyncFernApi",
    "AxisConvention",
    "BadRequestError",
    "CaptureSessionBatchUpdate",
    "CaptureSessionCreate",
    "CaptureSessionManifest",
    "CaptureSessionRead",
    "CaptureSessionsExpanded",
    "CreateGraphResponse",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "DeviceType",
    "ExpandedCaptureSession",
    "ExpandedReconstruction",
    "FernApi",
    "FernApiEnvironment",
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
    "__version__",
    "default",
]
