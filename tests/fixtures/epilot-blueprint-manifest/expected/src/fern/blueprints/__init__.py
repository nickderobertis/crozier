



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        AddBlueprintResourceResponse,
        BulkAddBlueprintResourcesResponse,
        BulkDeleteBlueprintResourcesResponse,
        BulkUpdateBlueprintResourcesResponse,
        DeleteBlueprintNoteResponse,
        DeleteBlueprintResourceResponse,
        ExportBlueprintResponse,
        FormatBlueprintDescriptionResponse,
        GetBlueprintLineageV3Response,
        InstallBlueprintRequestMode,
        InstallBlueprintRequestSourceBlueprintType,
        InstallBlueprintResponse,
        InstallBlueprintV3RequestSessionCredentials,
        InstallBlueprintV3RequestSourceBlueprintType,
        InstallBlueprintV3Response,
        ListBlueprintsResponse,
        ListInstalledMarketplaceBlueprintsResponse,
        ListMarketplaceSlugsResponse,
        ListMarketplaceSlugsResponseResultsItem,
        PreInstallBlueprintRequestSourceBlueprintType,
        PreInstallBlueprintV3RequestSourceBlueprintType,
        PublishBlueprintResponse,
        PublishBlueprintV3Response,
        RestoreBlueprintDeploymentV3Response,
        SyncDependenciesRequestTrigger,
        SyncDependenciesResponse,
        UpdateBlueprintResourceResponse,
        ValidateBlueprintResponse,
        VerifyBlueprintRequestSyncEngine,
        VerifyBlueprintResponse,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "AddBlueprintResourceResponse": ".types",
    "BulkAddBlueprintResourcesResponse": ".types",
    "BulkDeleteBlueprintResourcesResponse": ".types",
    "BulkUpdateBlueprintResourcesResponse": ".types",
    "DeleteBlueprintNoteResponse": ".types",
    "DeleteBlueprintResourceResponse": ".types",
    "ExportBlueprintResponse": ".types",
    "FormatBlueprintDescriptionResponse": ".types",
    "GetBlueprintLineageV3Response": ".types",
    "InstallBlueprintRequestMode": ".types",
    "InstallBlueprintRequestSourceBlueprintType": ".types",
    "InstallBlueprintResponse": ".types",
    "InstallBlueprintV3RequestSessionCredentials": ".types",
    "InstallBlueprintV3RequestSourceBlueprintType": ".types",
    "InstallBlueprintV3Response": ".types",
    "ListBlueprintsResponse": ".types",
    "ListInstalledMarketplaceBlueprintsResponse": ".types",
    "ListMarketplaceSlugsResponse": ".types",
    "ListMarketplaceSlugsResponseResultsItem": ".types",
    "PreInstallBlueprintRequestSourceBlueprintType": ".types",
    "PreInstallBlueprintV3RequestSourceBlueprintType": ".types",
    "PublishBlueprintResponse": ".types",
    "PublishBlueprintV3Response": ".types",
    "RestoreBlueprintDeploymentV3Response": ".types",
    "SyncDependenciesRequestTrigger": ".types",
    "SyncDependenciesResponse": ".types",
    "UpdateBlueprintResourceResponse": ".types",
    "ValidateBlueprintResponse": ".types",
    "VerifyBlueprintRequestSyncEngine": ".types",
    "VerifyBlueprintResponse": ".types",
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
    "AddBlueprintResourceResponse",
    "BulkAddBlueprintResourcesResponse",
    "BulkDeleteBlueprintResourcesResponse",
    "BulkUpdateBlueprintResourcesResponse",
    "DeleteBlueprintNoteResponse",
    "DeleteBlueprintResourceResponse",
    "ExportBlueprintResponse",
    "FormatBlueprintDescriptionResponse",
    "GetBlueprintLineageV3Response",
    "InstallBlueprintRequestMode",
    "InstallBlueprintRequestSourceBlueprintType",
    "InstallBlueprintResponse",
    "InstallBlueprintV3RequestSessionCredentials",
    "InstallBlueprintV3RequestSourceBlueprintType",
    "InstallBlueprintV3Response",
    "ListBlueprintsResponse",
    "ListInstalledMarketplaceBlueprintsResponse",
    "ListMarketplaceSlugsResponse",
    "ListMarketplaceSlugsResponseResultsItem",
    "PreInstallBlueprintRequestSourceBlueprintType",
    "PreInstallBlueprintV3RequestSourceBlueprintType",
    "PublishBlueprintResponse",
    "PublishBlueprintV3Response",
    "RestoreBlueprintDeploymentV3Response",
    "SyncDependenciesRequestTrigger",
    "SyncDependenciesResponse",
    "UpdateBlueprintResourceResponse",
    "ValidateBlueprintResponse",
    "VerifyBlueprintRequestSyncEngine",
    "VerifyBlueprintResponse",
]
