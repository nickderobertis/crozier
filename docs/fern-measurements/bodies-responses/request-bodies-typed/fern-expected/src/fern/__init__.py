



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        Address,
        Attributes,
        Cat,
        CatSkill,
        CheckPermissionsRequestValue,
        CoverUrl,
        CreateQuoteRequestKind,
        Deployment,
        DescribeVolumeRequest,
        Dog,
        FlagSnapshot,
        FlagSnapshotValue,
        ItemId,
        ItemIds,
        Level,
        MergeBranchOperationType,
        Pet,
        Pet_Cat,
        Pet_Dog,
        Priority,
        PutFlagOverridesRequestValue,
        RaiseVolumeRequest,
        RefreshRequest,
        ReportLines,
        Resource,
        Resources,
        SetMuteRequest,
        SetStatusRequestBody,
        SetVolumeRequest,
        TryMuteRequest,
        Unit,
        UpdatePetRequest,
        UpdatePetRequest_Cat,
        UpdatePetRequest_Dog,
        Workload,
        WorkloadService,
        WorkloadWasm,
        Workload_Service,
        Workload_Wasm,
    )
    from . import covers
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "Address": ".types",
    "AsyncFernApi": ".client",
    "Attributes": ".types",
    "Cat": ".types",
    "CatSkill": ".types",
    "CheckPermissionsRequestValue": ".types",
    "CoverUrl": ".types",
    "CreateQuoteRequestKind": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "Deployment": ".types",
    "DescribeVolumeRequest": ".types",
    "Dog": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "FlagSnapshot": ".types",
    "FlagSnapshotValue": ".types",
    "ItemId": ".types",
    "ItemIds": ".types",
    "Level": ".types",
    "MergeBranchOperationType": ".types",
    "Pet": ".types",
    "Pet_Cat": ".types",
    "Pet_Dog": ".types",
    "Priority": ".types",
    "PutFlagOverridesRequestValue": ".types",
    "RaiseVolumeRequest": ".types",
    "RefreshRequest": ".types",
    "ReportLines": ".types",
    "Resource": ".types",
    "Resources": ".types",
    "SetMuteRequest": ".types",
    "SetStatusRequestBody": ".types",
    "SetVolumeRequest": ".types",
    "TryMuteRequest": ".types",
    "Unit": ".types",
    "UpdatePetRequest": ".types",
    "UpdatePetRequest_Cat": ".types",
    "UpdatePetRequest_Dog": ".types",
    "Workload": ".types",
    "WorkloadService": ".types",
    "WorkloadWasm": ".types",
    "Workload_Service": ".types",
    "Workload_Wasm": ".types",
    "__version__": ".version",
    "covers": ".covers",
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
    "Address",
    "AsyncFernApi",
    "Attributes",
    "Cat",
    "CatSkill",
    "CheckPermissionsRequestValue",
    "CoverUrl",
    "CreateQuoteRequestKind",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "Deployment",
    "DescribeVolumeRequest",
    "Dog",
    "FernApi",
    "FernApiEnvironment",
    "FlagSnapshot",
    "FlagSnapshotValue",
    "ItemId",
    "ItemIds",
    "Level",
    "MergeBranchOperationType",
    "Pet",
    "Pet_Cat",
    "Pet_Dog",
    "Priority",
    "PutFlagOverridesRequestValue",
    "RaiseVolumeRequest",
    "RefreshRequest",
    "ReportLines",
    "Resource",
    "Resources",
    "SetMuteRequest",
    "SetStatusRequestBody",
    "SetVolumeRequest",
    "TryMuteRequest",
    "Unit",
    "UpdatePetRequest",
    "UpdatePetRequest_Cat",
    "UpdatePetRequest_Dog",
    "Workload",
    "WorkloadService",
    "WorkloadWasm",
    "Workload_Service",
    "Workload_Wasm",
    "__version__",
    "covers",
]
