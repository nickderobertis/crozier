



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        AccessorHealth,
        ActionKey,
        AnimationSnapshot,
        AtmosphereSnapshot,
        AttitudeFrame,
        AttitudeMode,
        BodySnapshot,
        DecouplerSnapshot,
        DockingSnapshot,
        EncounterSnapshot,
        EngineSnapshot,
        EnvironmentSnapshot,
        Error,
        ErrorErrno,
        GeneratorSnapshot,
        LightSnapshot,
        NavballSnapshot,
        OceanSnapshot,
        OrbitSnapshot,
        Quat,
        RcsSnapshot,
        SimEvent,
        SimSnapshot,
        SolarSnapshot,
        Status,
        SystemSnapshot,
        TankSnapshot,
        Time,
        Vec3,
        Vec3Array,
        VesselSnapshot,
        VesselTelemetry,
        VesselTelemetryAlt,
        VesselTelemetryMass,
        VesselTelemetryOrbit,
        VesselTelemetryPower,
        VesselTelemetryVel,
    )
    from .errors import (
        BadRequestError,
        ConflictError,
        ContentTooLargeError,
        ForbiddenError,
        GatewayTimeoutError,
        InsufficientStorageError,
        NotFoundError,
        NotImplementedError,
    )
    from . import audio, control, fields, meta, snapshot, streams, textures, vessels, world
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .audio import (
        DeleteAudioClipResponse,
        DeleteAudioClipResponseOutcome,
        ListAudioClipsResponseItem,
        UploadAudioClipResponse,
        UploadAudioClipResponseOutcome,
    )
    from .client import AsyncFernApi, FernApi
    from .control import SubmitCommandResponse, SubmitCommandResponseOutcome
    from .environment import FernApiEnvironment
    from .fields import ReadFieldRequestStream, WriteFieldResponse, WriteFieldResponseOutcome
    from .streams import WaitForTimeResponse
    from .textures import (
        DeleteClutterTextureResponse,
        DeleteClutterTextureResponseOutcome,
        ListClutterTexturesResponseItem,
        UploadClutterTextureResponse,
        UploadClutterTextureResponseOutcome,
    )
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AccessorHealth": ".types",
    "ActionKey": ".types",
    "AnimationSnapshot": ".types",
    "AsyncFernApi": ".client",
    "AtmosphereSnapshot": ".types",
    "AttitudeFrame": ".types",
    "AttitudeMode": ".types",
    "BadRequestError": ".errors",
    "BodySnapshot": ".types",
    "ConflictError": ".errors",
    "ContentTooLargeError": ".errors",
    "DecouplerSnapshot": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "DeleteAudioClipResponse": ".audio",
    "DeleteAudioClipResponseOutcome": ".audio",
    "DeleteClutterTextureResponse": ".textures",
    "DeleteClutterTextureResponseOutcome": ".textures",
    "DockingSnapshot": ".types",
    "EncounterSnapshot": ".types",
    "EngineSnapshot": ".types",
    "EnvironmentSnapshot": ".types",
    "Error": ".types",
    "ErrorErrno": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "ForbiddenError": ".errors",
    "GatewayTimeoutError": ".errors",
    "GeneratorSnapshot": ".types",
    "InsufficientStorageError": ".errors",
    "LightSnapshot": ".types",
    "ListAudioClipsResponseItem": ".audio",
    "ListClutterTexturesResponseItem": ".textures",
    "NavballSnapshot": ".types",
    "NotFoundError": ".errors",
    "NotImplementedError": ".errors",
    "OceanSnapshot": ".types",
    "OrbitSnapshot": ".types",
    "Quat": ".types",
    "RcsSnapshot": ".types",
    "ReadFieldRequestStream": ".fields",
    "SimEvent": ".types",
    "SimSnapshot": ".types",
    "SolarSnapshot": ".types",
    "Status": ".types",
    "SubmitCommandResponse": ".control",
    "SubmitCommandResponseOutcome": ".control",
    "SystemSnapshot": ".types",
    "TankSnapshot": ".types",
    "Time": ".types",
    "UploadAudioClipResponse": ".audio",
    "UploadAudioClipResponseOutcome": ".audio",
    "UploadClutterTextureResponse": ".textures",
    "UploadClutterTextureResponseOutcome": ".textures",
    "Vec3": ".types",
    "Vec3Array": ".types",
    "VesselSnapshot": ".types",
    "VesselTelemetry": ".types",
    "VesselTelemetryAlt": ".types",
    "VesselTelemetryMass": ".types",
    "VesselTelemetryOrbit": ".types",
    "VesselTelemetryPower": ".types",
    "VesselTelemetryVel": ".types",
    "WaitForTimeResponse": ".streams",
    "WriteFieldResponse": ".fields",
    "WriteFieldResponseOutcome": ".fields",
    "__version__": ".version",
    "audio": ".audio",
    "control": ".control",
    "fields": ".fields",
    "meta": ".meta",
    "snapshot": ".snapshot",
    "streams": ".streams",
    "textures": ".textures",
    "vessels": ".vessels",
    "world": ".world",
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
    "AccessorHealth",
    "ActionKey",
    "AnimationSnapshot",
    "AsyncFernApi",
    "AtmosphereSnapshot",
    "AttitudeFrame",
    "AttitudeMode",
    "BadRequestError",
    "BodySnapshot",
    "ConflictError",
    "ContentTooLargeError",
    "DecouplerSnapshot",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "DeleteAudioClipResponse",
    "DeleteAudioClipResponseOutcome",
    "DeleteClutterTextureResponse",
    "DeleteClutterTextureResponseOutcome",
    "DockingSnapshot",
    "EncounterSnapshot",
    "EngineSnapshot",
    "EnvironmentSnapshot",
    "Error",
    "ErrorErrno",
    "FernApi",
    "FernApiEnvironment",
    "ForbiddenError",
    "GatewayTimeoutError",
    "GeneratorSnapshot",
    "InsufficientStorageError",
    "LightSnapshot",
    "ListAudioClipsResponseItem",
    "ListClutterTexturesResponseItem",
    "NavballSnapshot",
    "NotFoundError",
    "NotImplementedError",
    "OceanSnapshot",
    "OrbitSnapshot",
    "Quat",
    "RcsSnapshot",
    "ReadFieldRequestStream",
    "SimEvent",
    "SimSnapshot",
    "SolarSnapshot",
    "Status",
    "SubmitCommandResponse",
    "SubmitCommandResponseOutcome",
    "SystemSnapshot",
    "TankSnapshot",
    "Time",
    "UploadAudioClipResponse",
    "UploadAudioClipResponseOutcome",
    "UploadClutterTextureResponse",
    "UploadClutterTextureResponseOutcome",
    "Vec3",
    "Vec3Array",
    "VesselSnapshot",
    "VesselTelemetry",
    "VesselTelemetryAlt",
    "VesselTelemetryMass",
    "VesselTelemetryOrbit",
    "VesselTelemetryPower",
    "VesselTelemetryVel",
    "WaitForTimeResponse",
    "WriteFieldResponse",
    "WriteFieldResponseOutcome",
    "__version__",
    "audio",
    "control",
    "fields",
    "meta",
    "snapshot",
    "streams",
    "textures",
    "vessels",
    "world",
]
