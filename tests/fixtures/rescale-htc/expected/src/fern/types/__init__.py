



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .architecture import Architecture
    from .autoscaling_config import AutoscalingConfig
    from .autoscaling_profile import AutoscalingProfile
    from .aws_account_permissions import AwsAccountPermissions
    from .cloud_account_permissions import CloudAccountPermissions
    from .cloud_account_provisioning_response import CloudAccountProvisioningResponse
    from .cloud_provider import CloudProvider
    from .compute_configuration import ComputeConfiguration
    from .conflict_error_body import ConflictErrorBody
    from .container_details import ContainerDetails
    from .core_type_request import CoreTypeRequest
    from .core_type_request1 import CoreTypeRequest1
    from .derived_compute_attributes import DerivedComputeAttributes
    from .env_pair import EnvPair
    from .experimental_fields import ExperimentalFields
    from .feature_flags_result import FeatureFlagsResult
    from .htc_cloud_account import HtcCloudAccount
    from .htc_cloud_account_network_configuration import HtcCloudAccountNetworkConfiguration
    from .htc_cluster import HtcCluster
    from .htc_cluster_status_response import HtcClusterStatusResponse
    from .htc_compute_environment import HtcComputeEnvironment
    from .htc_image_status import HtcImageStatus
    from .htc_images import HtcImages
    from .htc_infra_resource import HtcInfraResource
    from .htc_job import HtcJob
    from .htc_job_definition import HtcJobDefinition
    from .htc_job_definition_envs_item import HtcJobDefinitionEnvsItem
    from .htc_job_error_code_name import HtcJobErrorCodeName
    from .htc_job_submit_request import HtcJobSubmitRequest
    from .htc_log_event import HtcLogEvent
    from .htc_node_pool import HtcNodePool
    from .htc_project import HtcProject
    from .htc_project_limit import HtcProjectLimit
    from .htc_region_admin_settings import HtcRegionAdminSettings
    from .htc_region_compute_settings import HtcRegionComputeSettings
    from .htc_region_configuration import HtcRegionConfiguration
    from .htc_region_settings import HtcRegionSettings
    from .htc_region_storage_settings import HtcRegionStorageSettings
    from .htc_repository import HtcRepository
    from .htc_rescale_workspace import HtcRescaleWorkspace
    from .htc_retry_strategy import HtcRetryStrategy
    from .htc_task import HtcTask
    from .htc_token import HtcToken
    from .htc_workspace_limit import HtcWorkspaceLimit
    from .instance_labels import InstanceLabels
    from .instant import Instant
    from .job_execution_environment import JobExecutionEnvironment
    from .job_priority import JobPriority
    from .job_status_summary import JobStatusSummary
    from .job_status_summary_job_statuses import JobStatusSummaryJobStatuses
    from .json_web_key import JsonWebKey
    from .json_web_key_set import JsonWebKeySet
    from .key import Key
    from .lifecycle_status import LifecycleStatus
    from .modifier_role import ModifierRole
    from .name_value_pair import NameValuePair
    from .network_configuration import NetworkConfiguration
    from .not_found_error_body import NotFoundErrorBody
    from .o_auth2error_response import OAuth2ErrorResponse
    from .o_auth2token import OAuth2Token
    from .organization import Organization
    from .presigned_put_url_response import PresignedPutUrlResponse
    from .presigned_put_url_response_url import PresignedPutUrlResponseUrl
    from .public_key import PublicKey
    from .region_provisioning_response import RegionProvisioningResponse
    from .region_storage_option import RegionStorageOption
    from .regional_routing import RegionalRouting
    from .regional_storage_response import RegionalStorageResponse
    from .regional_store import RegionalStore
    from .rescale_flag import RescaleFlag
    from .rescale_job_status import RescaleJobStatus
    from .rescale_job_status_event import RescaleJobStatusEvent
    from .rescale_region import RescaleRegion
    from .rescale_user import RescaleUser
    from .sce_configuration import SceConfiguration
    from .status import Status
    from .status1 import Status1
    from .storage_access_token import StorageAccessToken
    from .storage_access_tokens import StorageAccessTokens
    from .storage_configuration import StorageConfiguration
    from .supported_rescale_region import SupportedRescaleRegion
    from .tag import Tag
    from .task_retention_policy import TaskRetentionPolicy
    from .view_type import ViewType
    from .who_am_i import WhoAmI
    from .workspace import Workspace
    from .workspace_task_retention_policy import WorkspaceTaskRetentionPolicy
_dynamic_imports: typing.Dict[str, str] = {
    "Architecture": ".architecture",
    "AutoscalingConfig": ".autoscaling_config",
    "AutoscalingProfile": ".autoscaling_profile",
    "AwsAccountPermissions": ".aws_account_permissions",
    "CloudAccountPermissions": ".cloud_account_permissions",
    "CloudAccountProvisioningResponse": ".cloud_account_provisioning_response",
    "CloudProvider": ".cloud_provider",
    "ComputeConfiguration": ".compute_configuration",
    "ConflictErrorBody": ".conflict_error_body",
    "ContainerDetails": ".container_details",
    "CoreTypeRequest": ".core_type_request",
    "CoreTypeRequest1": ".core_type_request1",
    "DerivedComputeAttributes": ".derived_compute_attributes",
    "EnvPair": ".env_pair",
    "ExperimentalFields": ".experimental_fields",
    "FeatureFlagsResult": ".feature_flags_result",
    "HtcCloudAccount": ".htc_cloud_account",
    "HtcCloudAccountNetworkConfiguration": ".htc_cloud_account_network_configuration",
    "HtcCluster": ".htc_cluster",
    "HtcClusterStatusResponse": ".htc_cluster_status_response",
    "HtcComputeEnvironment": ".htc_compute_environment",
    "HtcImageStatus": ".htc_image_status",
    "HtcImages": ".htc_images",
    "HtcInfraResource": ".htc_infra_resource",
    "HtcJob": ".htc_job",
    "HtcJobDefinition": ".htc_job_definition",
    "HtcJobDefinitionEnvsItem": ".htc_job_definition_envs_item",
    "HtcJobErrorCodeName": ".htc_job_error_code_name",
    "HtcJobSubmitRequest": ".htc_job_submit_request",
    "HtcLogEvent": ".htc_log_event",
    "HtcNodePool": ".htc_node_pool",
    "HtcProject": ".htc_project",
    "HtcProjectLimit": ".htc_project_limit",
    "HtcRegionAdminSettings": ".htc_region_admin_settings",
    "HtcRegionComputeSettings": ".htc_region_compute_settings",
    "HtcRegionConfiguration": ".htc_region_configuration",
    "HtcRegionSettings": ".htc_region_settings",
    "HtcRegionStorageSettings": ".htc_region_storage_settings",
    "HtcRepository": ".htc_repository",
    "HtcRescaleWorkspace": ".htc_rescale_workspace",
    "HtcRetryStrategy": ".htc_retry_strategy",
    "HtcTask": ".htc_task",
    "HtcToken": ".htc_token",
    "HtcWorkspaceLimit": ".htc_workspace_limit",
    "InstanceLabels": ".instance_labels",
    "Instant": ".instant",
    "JobExecutionEnvironment": ".job_execution_environment",
    "JobPriority": ".job_priority",
    "JobStatusSummary": ".job_status_summary",
    "JobStatusSummaryJobStatuses": ".job_status_summary_job_statuses",
    "JsonWebKey": ".json_web_key",
    "JsonWebKeySet": ".json_web_key_set",
    "Key": ".key",
    "LifecycleStatus": ".lifecycle_status",
    "ModifierRole": ".modifier_role",
    "NameValuePair": ".name_value_pair",
    "NetworkConfiguration": ".network_configuration",
    "NotFoundErrorBody": ".not_found_error_body",
    "OAuth2ErrorResponse": ".o_auth2error_response",
    "OAuth2Token": ".o_auth2token",
    "Organization": ".organization",
    "PresignedPutUrlResponse": ".presigned_put_url_response",
    "PresignedPutUrlResponseUrl": ".presigned_put_url_response_url",
    "PublicKey": ".public_key",
    "RegionProvisioningResponse": ".region_provisioning_response",
    "RegionStorageOption": ".region_storage_option",
    "RegionalRouting": ".regional_routing",
    "RegionalStorageResponse": ".regional_storage_response",
    "RegionalStore": ".regional_store",
    "RescaleFlag": ".rescale_flag",
    "RescaleJobStatus": ".rescale_job_status",
    "RescaleJobStatusEvent": ".rescale_job_status_event",
    "RescaleRegion": ".rescale_region",
    "RescaleUser": ".rescale_user",
    "SceConfiguration": ".sce_configuration",
    "Status": ".status",
    "Status1": ".status1",
    "StorageAccessToken": ".storage_access_token",
    "StorageAccessTokens": ".storage_access_tokens",
    "StorageConfiguration": ".storage_configuration",
    "SupportedRescaleRegion": ".supported_rescale_region",
    "Tag": ".tag",
    "TaskRetentionPolicy": ".task_retention_policy",
    "ViewType": ".view_type",
    "WhoAmI": ".who_am_i",
    "Workspace": ".workspace",
    "WorkspaceTaskRetentionPolicy": ".workspace_task_retention_policy",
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
    "Architecture",
    "AutoscalingConfig",
    "AutoscalingProfile",
    "AwsAccountPermissions",
    "CloudAccountPermissions",
    "CloudAccountProvisioningResponse",
    "CloudProvider",
    "ComputeConfiguration",
    "ConflictErrorBody",
    "ContainerDetails",
    "CoreTypeRequest",
    "CoreTypeRequest1",
    "DerivedComputeAttributes",
    "EnvPair",
    "ExperimentalFields",
    "FeatureFlagsResult",
    "HtcCloudAccount",
    "HtcCloudAccountNetworkConfiguration",
    "HtcCluster",
    "HtcClusterStatusResponse",
    "HtcComputeEnvironment",
    "HtcImageStatus",
    "HtcImages",
    "HtcInfraResource",
    "HtcJob",
    "HtcJobDefinition",
    "HtcJobDefinitionEnvsItem",
    "HtcJobErrorCodeName",
    "HtcJobSubmitRequest",
    "HtcLogEvent",
    "HtcNodePool",
    "HtcProject",
    "HtcProjectLimit",
    "HtcRegionAdminSettings",
    "HtcRegionComputeSettings",
    "HtcRegionConfiguration",
    "HtcRegionSettings",
    "HtcRegionStorageSettings",
    "HtcRepository",
    "HtcRescaleWorkspace",
    "HtcRetryStrategy",
    "HtcTask",
    "HtcToken",
    "HtcWorkspaceLimit",
    "InstanceLabels",
    "Instant",
    "JobExecutionEnvironment",
    "JobPriority",
    "JobStatusSummary",
    "JobStatusSummaryJobStatuses",
    "JsonWebKey",
    "JsonWebKeySet",
    "Key",
    "LifecycleStatus",
    "ModifierRole",
    "NameValuePair",
    "NetworkConfiguration",
    "NotFoundErrorBody",
    "OAuth2ErrorResponse",
    "OAuth2Token",
    "Organization",
    "PresignedPutUrlResponse",
    "PresignedPutUrlResponseUrl",
    "PublicKey",
    "RegionProvisioningResponse",
    "RegionStorageOption",
    "RegionalRouting",
    "RegionalStorageResponse",
    "RegionalStore",
    "RescaleFlag",
    "RescaleJobStatus",
    "RescaleJobStatusEvent",
    "RescaleRegion",
    "RescaleUser",
    "SceConfiguration",
    "Status",
    "Status1",
    "StorageAccessToken",
    "StorageAccessTokens",
    "StorageConfiguration",
    "SupportedRescaleRegion",
    "Tag",
    "TaskRetentionPolicy",
    "ViewType",
    "WhoAmI",
    "Workspace",
    "WorkspaceTaskRetentionPolicy",
]
