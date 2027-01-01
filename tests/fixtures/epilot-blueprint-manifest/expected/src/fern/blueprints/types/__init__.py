



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .add_blueprint_resource_response import AddBlueprintResourceResponse
    from .bulk_add_blueprint_resources_response import BulkAddBlueprintResourcesResponse
    from .bulk_delete_blueprint_resources_response import BulkDeleteBlueprintResourcesResponse
    from .bulk_update_blueprint_resources_response import BulkUpdateBlueprintResourcesResponse
    from .delete_blueprint_note_response import DeleteBlueprintNoteResponse
    from .delete_blueprint_resource_response import DeleteBlueprintResourceResponse
    from .export_blueprint_response import ExportBlueprintResponse
    from .format_blueprint_description_response import FormatBlueprintDescriptionResponse
    from .get_blueprint_lineage_v3response import GetBlueprintLineageV3Response
    from .install_blueprint_request_mode import InstallBlueprintRequestMode
    from .install_blueprint_request_source_blueprint_type import InstallBlueprintRequestSourceBlueprintType
    from .install_blueprint_response import InstallBlueprintResponse
    from .install_blueprint_v3request_session_credentials import InstallBlueprintV3RequestSessionCredentials
    from .install_blueprint_v3request_source_blueprint_type import InstallBlueprintV3RequestSourceBlueprintType
    from .install_blueprint_v3response import InstallBlueprintV3Response
    from .list_blueprints_response import ListBlueprintsResponse
    from .list_installed_marketplace_blueprints_response import ListInstalledMarketplaceBlueprintsResponse
    from .list_marketplace_slugs_response import ListMarketplaceSlugsResponse
    from .list_marketplace_slugs_response_results_item import ListMarketplaceSlugsResponseResultsItem
    from .pre_install_blueprint_request_source_blueprint_type import PreInstallBlueprintRequestSourceBlueprintType
    from .pre_install_blueprint_v3request_source_blueprint_type import PreInstallBlueprintV3RequestSourceBlueprintType
    from .publish_blueprint_response import PublishBlueprintResponse
    from .publish_blueprint_v3response import PublishBlueprintV3Response
    from .restore_blueprint_deployment_v3response import RestoreBlueprintDeploymentV3Response
    from .sync_dependencies_request_trigger import SyncDependenciesRequestTrigger
    from .sync_dependencies_response import SyncDependenciesResponse
    from .update_blueprint_resource_response import UpdateBlueprintResourceResponse
    from .validate_blueprint_response import ValidateBlueprintResponse
    from .verify_blueprint_request_sync_engine import VerifyBlueprintRequestSyncEngine
    from .verify_blueprint_response import VerifyBlueprintResponse
_dynamic_imports: typing.Dict[str, str] = {
    "AddBlueprintResourceResponse": ".add_blueprint_resource_response",
    "BulkAddBlueprintResourcesResponse": ".bulk_add_blueprint_resources_response",
    "BulkDeleteBlueprintResourcesResponse": ".bulk_delete_blueprint_resources_response",
    "BulkUpdateBlueprintResourcesResponse": ".bulk_update_blueprint_resources_response",
    "DeleteBlueprintNoteResponse": ".delete_blueprint_note_response",
    "DeleteBlueprintResourceResponse": ".delete_blueprint_resource_response",
    "ExportBlueprintResponse": ".export_blueprint_response",
    "FormatBlueprintDescriptionResponse": ".format_blueprint_description_response",
    "GetBlueprintLineageV3Response": ".get_blueprint_lineage_v3response",
    "InstallBlueprintRequestMode": ".install_blueprint_request_mode",
    "InstallBlueprintRequestSourceBlueprintType": ".install_blueprint_request_source_blueprint_type",
    "InstallBlueprintResponse": ".install_blueprint_response",
    "InstallBlueprintV3RequestSessionCredentials": ".install_blueprint_v3request_session_credentials",
    "InstallBlueprintV3RequestSourceBlueprintType": ".install_blueprint_v3request_source_blueprint_type",
    "InstallBlueprintV3Response": ".install_blueprint_v3response",
    "ListBlueprintsResponse": ".list_blueprints_response",
    "ListInstalledMarketplaceBlueprintsResponse": ".list_installed_marketplace_blueprints_response",
    "ListMarketplaceSlugsResponse": ".list_marketplace_slugs_response",
    "ListMarketplaceSlugsResponseResultsItem": ".list_marketplace_slugs_response_results_item",
    "PreInstallBlueprintRequestSourceBlueprintType": ".pre_install_blueprint_request_source_blueprint_type",
    "PreInstallBlueprintV3RequestSourceBlueprintType": ".pre_install_blueprint_v3request_source_blueprint_type",
    "PublishBlueprintResponse": ".publish_blueprint_response",
    "PublishBlueprintV3Response": ".publish_blueprint_v3response",
    "RestoreBlueprintDeploymentV3Response": ".restore_blueprint_deployment_v3response",
    "SyncDependenciesRequestTrigger": ".sync_dependencies_request_trigger",
    "SyncDependenciesResponse": ".sync_dependencies_response",
    "UpdateBlueprintResourceResponse": ".update_blueprint_resource_response",
    "ValidateBlueprintResponse": ".validate_blueprint_response",
    "VerifyBlueprintRequestSyncEngine": ".verify_blueprint_request_sync_engine",
    "VerifyBlueprintResponse": ".verify_blueprint_response",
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
