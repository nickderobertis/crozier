



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .resources_spec_request import ResourcesSpecRequest
    from .resources_spec_request_disk import ResourcesSpecRequestDisk
    from .resources_spec_request_gpu import ResourcesSpecRequestGpu
    from .resources_spec_request_shm_size import ResourcesSpecRequestShmSize
    from .resources_spec_request_memory import ResourcesSpecRequestMemory
    from .resources_spec_request_cpu import ResourcesSpecRequestCpu
    from .accelerator_vendor import AcceleratorVendor
    from .acm_gateway_certificate_request import AcmGatewayCertificateRequest
    from .aws_volume_configuration_request import AwsVolumeConfigurationRequest
    from .aws_volume_configuration_request_auto_cleanup_duration import AwsVolumeConfigurationRequestAutoCleanupDuration
    from .aws_volume_configuration_request_type import AwsVolumeConfigurationRequestType
    from .backend_type import BackendType
    from .cpu_architecture import CpuArchitecture
    from .cpu_spec_request import CpuSpecRequest
    from .cpu_spec_request_count import CpuSpecRequestCount
    from .creation_policy import CreationPolicy
    from .dev_environment_configuration_request import DevEnvironmentConfigurationRequest
    from .dev_environment_configuration_request_files_item import DevEnvironmentConfigurationRequestFilesItem
    from .dev_environment_configuration_request_fleets_item import DevEnvironmentConfigurationRequestFleetsItem
    from .dev_environment_configuration_request_ide import DevEnvironmentConfigurationRequestIde
    from .dev_environment_configuration_request_ide_one import DevEnvironmentConfigurationRequestIdeOne
    from .dev_environment_configuration_request_ide_three import DevEnvironmentConfigurationRequestIdeThree
    from .dev_environment_configuration_request_ide_two import DevEnvironmentConfigurationRequestIdeTwo
    from .dev_environment_configuration_request_ide_zero import DevEnvironmentConfigurationRequestIdeZero
    from .dev_environment_configuration_request_idle_duration import DevEnvironmentConfigurationRequestIdleDuration
    from .dev_environment_configuration_request_inactivity_duration import (
        DevEnvironmentConfigurationRequestInactivityDuration,
    )
    from .dev_environment_configuration_request_inactivity_duration_zero import (
        DevEnvironmentConfigurationRequestInactivityDurationZero,
    )
    from .dev_environment_configuration_request_instances_item import DevEnvironmentConfigurationRequestInstancesItem
    from .dev_environment_configuration_request_max_duration import DevEnvironmentConfigurationRequestMaxDuration
    from .dev_environment_configuration_request_max_duration_zero import (
        DevEnvironmentConfigurationRequestMaxDurationZero,
    )
    from .dev_environment_configuration_request_ports_item import DevEnvironmentConfigurationRequestPortsItem
    from .dev_environment_configuration_request_retry import DevEnvironmentConfigurationRequestRetry
    from .dev_environment_configuration_request_stop_duration import DevEnvironmentConfigurationRequestStopDuration
    from .dev_environment_configuration_request_stop_duration_zero import (
        DevEnvironmentConfigurationRequestStopDurationZero,
    )
    from .dev_environment_configuration_request_volumes_item import DevEnvironmentConfigurationRequestVolumesItem
    from .disk_spec_request import DiskSpecRequest
    from .disk_spec_request_size import DiskSpecRequestSize
    from .entity_reference_request import EntityReferenceRequest
    from .env import Env
    from .env_one_value import EnvOneValue
    from .env_sentinel_request import EnvSentinelRequest
    from .file_archive_mapping_request import FileArchiveMappingRequest
    from .file_path_mapping_request import FilePathMappingRequest
    from .fleet_configuration_request import FleetConfigurationRequest
    from .fleet_configuration_request_blocks import FleetConfigurationRequestBlocks
    from .fleet_configuration_request_blocks_zero import FleetConfigurationRequestBlocksZero
    from .fleet_configuration_request_idle_duration import FleetConfigurationRequestIdleDuration
    from .fleet_configuration_request_nodes import FleetConfigurationRequestNodes
    from .fleet_configuration_request_retry import FleetConfigurationRequestRetry
    from .fleet_configuration_request_type import FleetConfigurationRequestType
    from .fleet_instance_selector_request import FleetInstanceSelectorRequest
    from .fleet_instance_selector_request_fleet import FleetInstanceSelectorRequestFleet
    from .fleet_nodes_spec_request import FleetNodesSpecRequest
    from .fleet_spec_request import FleetSpecRequest
    from .gateway_configuration_request import GatewayConfigurationRequest
    from .gateway_configuration_request_certificate import (
        GatewayConfigurationRequestCertificate,
        GatewayConfigurationRequestCertificate_Acm,
        GatewayConfigurationRequestCertificate_LetsEncrypt,
    )
    from .gateway_configuration_request_type import GatewayConfigurationRequestType
    from .gateway_spec_request import GatewaySpecRequest
    from .gcp_volume_configuration_request import GcpVolumeConfigurationRequest
    from .gcp_volume_configuration_request_auto_cleanup_duration import GcpVolumeConfigurationRequestAutoCleanupDuration
    from .gcp_volume_configuration_request_type import GcpVolumeConfigurationRequestType
    from .gpu_spec_request import GpuSpecRequest
    from .gpu_spec_request_count import GpuSpecRequestCount
    from .gpu_spec_request_memory import GpuSpecRequestMemory
    from .gpu_spec_request_name import GpuSpecRequestName
    from .gpu_spec_request_total_memory import GpuSpecRequestTotalMemory
    from .header_partitioning_key_request import HeaderPartitioningKeyRequest
    from .http_header_spec_request import HttpHeaderSpecRequest
    from .http_validation_error import HttpValidationError
    from .instance_group_placement import InstanceGroupPlacement
    from .instance_hostname_selector_request import InstanceHostnameSelectorRequest
    from .instance_mount_point_request import InstanceMountPointRequest
    from .instance_name_selector_request import InstanceNameSelectorRequest
    from .ip_address_partitioning_key_request import IpAddressPartitioningKeyRequest
    from .kubernetes_volume_configuration_request import KubernetesVolumeConfigurationRequest
    from .kubernetes_volume_configuration_request_auto_cleanup_duration import (
        KubernetesVolumeConfigurationRequestAutoCleanupDuration,
    )
    from .kubernetes_volume_configuration_request_type import KubernetesVolumeConfigurationRequestType
    from .lets_encrypt_gateway_certificate_request import LetsEncryptGatewayCertificateRequest
    from .local_run_repo_data_request import LocalRunRepoDataRequest
    from .open_ai_chat_model_request import OpenAiChatModelRequest
    from .open_ai_chat_model_request_format import OpenAiChatModelRequestFormat
    from .open_ai_chat_model_request_type import OpenAiChatModelRequestType
    from .port_mapping_request import PortMappingRequest
    from .probe_config_request import ProbeConfigRequest
    from .probe_config_request_interval import ProbeConfigRequestInterval
    from .probe_config_request_method import ProbeConfigRequestMethod
    from .probe_config_request_timeout import ProbeConfigRequestTimeout
    from .probe_config_request_type import ProbeConfigRequestType
    from .profile_request import ProfileRequest
    from .profile_request_fleets_item import ProfileRequestFleetsItem
    from .profile_request_idle_duration import ProfileRequestIdleDuration
    from .profile_request_instances_item import ProfileRequestInstancesItem
    from .profile_request_max_duration import ProfileRequestMaxDuration
    from .profile_request_max_duration_zero import ProfileRequestMaxDurationZero
    from .profile_request_retry import ProfileRequestRetry
    from .profile_request_stop_duration import ProfileRequestStopDuration
    from .profile_request_stop_duration_zero import ProfileRequestStopDurationZero
    from .profile_retry_request import ProfileRetryRequest
    from .profile_retry_request_duration import ProfileRetryRequestDuration
    from .python_version import PythonVersion
    from .range_int import RangeInt
    from .range_memory import RangeMemory
    from .rate_limit_request import RateLimitRequest
    from .rate_limit_request_key import RateLimitRequestKey, RateLimitRequestKey_Header, RateLimitRequestKey_IpAddress
    from .registry_auth_request import RegistryAuthRequest
    from .remote_run_repo_data_request import RemoteRunRepoDataRequest
    from .replica_group_request import ReplicaGroupRequest
    from .replica_group_router_config_request import ReplicaGroupRouterConfigRequest
    from .replica_group_router_config_request_type import ReplicaGroupRouterConfigRequestType
    from .repo_exists_action import RepoExistsAction
    from .repo_spec_request import RepoSpecRequest
    from .retry_event import RetryEvent
    from .run_spec_request import RunSpecRequest
    from .run_spec_request_configuration import (
        RunSpecRequestConfiguration,
        RunSpecRequestConfiguration_DevEnvironment,
        RunSpecRequestConfiguration_Service,
        RunSpecRequestConfiguration_Task,
    )
    from .run_spec_request_repo_data import (
        RunSpecRequestRepoData,
        RunSpecRequestRepoData_Local,
        RunSpecRequestRepoData_Remote,
        RunSpecRequestRepoData_Virtual,
    )
    from .runpod_volume_configuration_request import RunpodVolumeConfigurationRequest
    from .runpod_volume_configuration_request_auto_cleanup_duration import (
        RunpodVolumeConfigurationRequestAutoCleanupDuration,
    )
    from .runpod_volume_configuration_request_type import RunpodVolumeConfigurationRequestType
    from .scaling_spec_request import ScalingSpecRequest
    from .scaling_spec_request_metric import ScalingSpecRequestMetric
    from .schedule_request import ScheduleRequest
    from .schedule_request_cron import ScheduleRequestCron
    from .service_configuration_request import ServiceConfigurationRequest
    from .service_configuration_request_files_item import ServiceConfigurationRequestFilesItem
    from .service_configuration_request_fleets_item import ServiceConfigurationRequestFleetsItem
    from .service_configuration_request_gateway import ServiceConfigurationRequestGateway
    from .service_configuration_request_https import ServiceConfigurationRequestHttps
    from .service_configuration_request_https_one import ServiceConfigurationRequestHttpsOne
    from .service_configuration_request_idle_duration import ServiceConfigurationRequestIdleDuration
    from .service_configuration_request_instances_item import ServiceConfigurationRequestInstancesItem
    from .service_configuration_request_max_duration import ServiceConfigurationRequestMaxDuration
    from .service_configuration_request_max_duration_zero import ServiceConfigurationRequestMaxDurationZero
    from .service_configuration_request_model import ServiceConfigurationRequestModel
    from .service_configuration_request_port import ServiceConfigurationRequestPort
    from .service_configuration_request_replicas import ServiceConfigurationRequestReplicas
    from .service_configuration_request_retry import ServiceConfigurationRequestRetry
    from .service_configuration_request_stop_duration import ServiceConfigurationRequestStopDuration
    from .service_configuration_request_stop_duration_zero import ServiceConfigurationRequestStopDurationZero
    from .service_configuration_request_volumes_item import ServiceConfigurationRequestVolumesItem
    from .sg_lang_gateway_router_config_request import SgLangGatewayRouterConfigRequest
    from .sg_lang_gateway_router_config_request_policy import SgLangGatewayRouterConfigRequestPolicy
    from .sg_lang_gateway_router_config_request_type import SgLangGatewayRouterConfigRequestType
    from .sg_lang_service_router_config_request import SgLangServiceRouterConfigRequest
    from .sg_lang_service_router_config_request_policy import SgLangServiceRouterConfigRequestPolicy
    from .sg_lang_service_router_config_request_type import SgLangServiceRouterConfigRequestType
    from .spec_apply_request import SpecApplyRequest
    from .spec_apply_request_spec import SpecApplyRequestSpec
    from .spec_apply_response import SpecApplyResponse
    from .spec_apply_response_spec import SpecApplyResponseSpec
    from .spot_policy import SpotPolicy
    from .ssh_host_params_request import SshHostParamsRequest
    from .ssh_host_params_request_blocks import SshHostParamsRequestBlocks
    from .ssh_host_params_request_blocks_zero import SshHostParamsRequestBlocksZero
    from .ssh_key_request import SshKeyRequest
    from .ssh_params_request import SshParamsRequest
    from .ssh_params_request_hosts_item import SshParamsRequestHostsItem
    from .ssh_proxy_params_request import SshProxyParamsRequest
    from .startup_order import StartupOrder
    from .stop_criteria import StopCriteria
    from .task_configuration_request import TaskConfigurationRequest
    from .task_configuration_request_files_item import TaskConfigurationRequestFilesItem
    from .task_configuration_request_fleets_item import TaskConfigurationRequestFleetsItem
    from .task_configuration_request_idle_duration import TaskConfigurationRequestIdleDuration
    from .task_configuration_request_instances_item import TaskConfigurationRequestInstancesItem
    from .task_configuration_request_max_duration import TaskConfigurationRequestMaxDuration
    from .task_configuration_request_max_duration_zero import TaskConfigurationRequestMaxDurationZero
    from .task_configuration_request_ports_item import TaskConfigurationRequestPortsItem
    from .task_configuration_request_retry import TaskConfigurationRequestRetry
    from .task_configuration_request_stop_duration import TaskConfigurationRequestStopDuration
    from .task_configuration_request_stop_duration_zero import TaskConfigurationRequestStopDurationZero
    from .task_configuration_request_volumes_item import TaskConfigurationRequestVolumesItem
    from .tgi_chat_model_request import TgiChatModelRequest
    from .tgi_chat_model_request_format import TgiChatModelRequestFormat
    from .tgi_chat_model_request_type import TgiChatModelRequestType
    from .utilization_policy_request import UtilizationPolicyRequest
    from .utilization_policy_request_time_window import UtilizationPolicyRequestTimeWindow
    from .validation_error import ValidationError
    from .validation_error_loc_item import ValidationErrorLocItem
    from .vast_ai_offer_order import VastAiOfferOrder
    from .vast_ai_profile_options import VastAiProfileOptions
    from .vast_ai_profile_options_type import VastAiProfileOptionsType
    from .virtual_run_repo_data_request import VirtualRunRepoDataRequest
    from .volume_mount_point_request import VolumeMountPointRequest
    from .volume_mount_point_request_name import VolumeMountPointRequestName
    from .volume_spec_request import VolumeSpecRequest
    from .volume_spec_request_configuration import (
        VolumeSpecRequestConfiguration,
        VolumeSpecRequestConfiguration_Aws,
        VolumeSpecRequestConfiguration_Gcp,
        VolumeSpecRequestConfiguration_Kubernetes,
        VolumeSpecRequestConfiguration_Runpod,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "AcceleratorVendor": ".accelerator_vendor",
    "AcmGatewayCertificateRequest": ".acm_gateway_certificate_request",
    "AwsVolumeConfigurationRequest": ".aws_volume_configuration_request",
    "AwsVolumeConfigurationRequestAutoCleanupDuration": ".aws_volume_configuration_request_auto_cleanup_duration",
    "AwsVolumeConfigurationRequestType": ".aws_volume_configuration_request_type",
    "BackendType": ".backend_type",
    "CpuArchitecture": ".cpu_architecture",
    "CpuSpecRequest": ".cpu_spec_request",
    "CpuSpecRequestCount": ".cpu_spec_request_count",
    "CreationPolicy": ".creation_policy",
    "DevEnvironmentConfigurationRequest": ".dev_environment_configuration_request",
    "DevEnvironmentConfigurationRequestFilesItem": ".dev_environment_configuration_request_files_item",
    "DevEnvironmentConfigurationRequestFleetsItem": ".dev_environment_configuration_request_fleets_item",
    "DevEnvironmentConfigurationRequestIde": ".dev_environment_configuration_request_ide",
    "DevEnvironmentConfigurationRequestIdeOne": ".dev_environment_configuration_request_ide_one",
    "DevEnvironmentConfigurationRequestIdeThree": ".dev_environment_configuration_request_ide_three",
    "DevEnvironmentConfigurationRequestIdeTwo": ".dev_environment_configuration_request_ide_two",
    "DevEnvironmentConfigurationRequestIdeZero": ".dev_environment_configuration_request_ide_zero",
    "DevEnvironmentConfigurationRequestIdleDuration": ".dev_environment_configuration_request_idle_duration",
    "DevEnvironmentConfigurationRequestInactivityDuration": ".dev_environment_configuration_request_inactivity_duration",
    "DevEnvironmentConfigurationRequestInactivityDurationZero": ".dev_environment_configuration_request_inactivity_duration_zero",
    "DevEnvironmentConfigurationRequestInstancesItem": ".dev_environment_configuration_request_instances_item",
    "DevEnvironmentConfigurationRequestMaxDuration": ".dev_environment_configuration_request_max_duration",
    "DevEnvironmentConfigurationRequestMaxDurationZero": ".dev_environment_configuration_request_max_duration_zero",
    "DevEnvironmentConfigurationRequestPortsItem": ".dev_environment_configuration_request_ports_item",
    "DevEnvironmentConfigurationRequestRetry": ".dev_environment_configuration_request_retry",
    "DevEnvironmentConfigurationRequestStopDuration": ".dev_environment_configuration_request_stop_duration",
    "DevEnvironmentConfigurationRequestStopDurationZero": ".dev_environment_configuration_request_stop_duration_zero",
    "DevEnvironmentConfigurationRequestVolumesItem": ".dev_environment_configuration_request_volumes_item",
    "DiskSpecRequest": ".disk_spec_request",
    "DiskSpecRequestSize": ".disk_spec_request_size",
    "EntityReferenceRequest": ".entity_reference_request",
    "Env": ".env",
    "EnvOneValue": ".env_one_value",
    "EnvSentinelRequest": ".env_sentinel_request",
    "FileArchiveMappingRequest": ".file_archive_mapping_request",
    "FilePathMappingRequest": ".file_path_mapping_request",
    "FleetConfigurationRequest": ".fleet_configuration_request",
    "FleetConfigurationRequestBlocks": ".fleet_configuration_request_blocks",
    "FleetConfigurationRequestBlocksZero": ".fleet_configuration_request_blocks_zero",
    "FleetConfigurationRequestIdleDuration": ".fleet_configuration_request_idle_duration",
    "FleetConfigurationRequestNodes": ".fleet_configuration_request_nodes",
    "FleetConfigurationRequestRetry": ".fleet_configuration_request_retry",
    "FleetConfigurationRequestType": ".fleet_configuration_request_type",
    "FleetInstanceSelectorRequest": ".fleet_instance_selector_request",
    "FleetInstanceSelectorRequestFleet": ".fleet_instance_selector_request_fleet",
    "FleetNodesSpecRequest": ".fleet_nodes_spec_request",
    "FleetSpecRequest": ".fleet_spec_request",
    "GatewayConfigurationRequest": ".gateway_configuration_request",
    "GatewayConfigurationRequestCertificate": ".gateway_configuration_request_certificate",
    "GatewayConfigurationRequestCertificate_Acm": ".gateway_configuration_request_certificate",
    "GatewayConfigurationRequestCertificate_LetsEncrypt": ".gateway_configuration_request_certificate",
    "GatewayConfigurationRequestType": ".gateway_configuration_request_type",
    "GatewaySpecRequest": ".gateway_spec_request",
    "GcpVolumeConfigurationRequest": ".gcp_volume_configuration_request",
    "GcpVolumeConfigurationRequestAutoCleanupDuration": ".gcp_volume_configuration_request_auto_cleanup_duration",
    "GcpVolumeConfigurationRequestType": ".gcp_volume_configuration_request_type",
    "GpuSpecRequest": ".gpu_spec_request",
    "GpuSpecRequestCount": ".gpu_spec_request_count",
    "GpuSpecRequestMemory": ".gpu_spec_request_memory",
    "GpuSpecRequestName": ".gpu_spec_request_name",
    "GpuSpecRequestTotalMemory": ".gpu_spec_request_total_memory",
    "HeaderPartitioningKeyRequest": ".header_partitioning_key_request",
    "HttpHeaderSpecRequest": ".http_header_spec_request",
    "HttpValidationError": ".http_validation_error",
    "InstanceGroupPlacement": ".instance_group_placement",
    "InstanceHostnameSelectorRequest": ".instance_hostname_selector_request",
    "InstanceMountPointRequest": ".instance_mount_point_request",
    "InstanceNameSelectorRequest": ".instance_name_selector_request",
    "IpAddressPartitioningKeyRequest": ".ip_address_partitioning_key_request",
    "KubernetesVolumeConfigurationRequest": ".kubernetes_volume_configuration_request",
    "KubernetesVolumeConfigurationRequestAutoCleanupDuration": ".kubernetes_volume_configuration_request_auto_cleanup_duration",
    "KubernetesVolumeConfigurationRequestType": ".kubernetes_volume_configuration_request_type",
    "LetsEncryptGatewayCertificateRequest": ".lets_encrypt_gateway_certificate_request",
    "LocalRunRepoDataRequest": ".local_run_repo_data_request",
    "OpenAiChatModelRequest": ".open_ai_chat_model_request",
    "OpenAiChatModelRequestFormat": ".open_ai_chat_model_request_format",
    "OpenAiChatModelRequestType": ".open_ai_chat_model_request_type",
    "PortMappingRequest": ".port_mapping_request",
    "ProbeConfigRequest": ".probe_config_request",
    "ProbeConfigRequestInterval": ".probe_config_request_interval",
    "ProbeConfigRequestMethod": ".probe_config_request_method",
    "ProbeConfigRequestTimeout": ".probe_config_request_timeout",
    "ProbeConfigRequestType": ".probe_config_request_type",
    "ProfileRequest": ".profile_request",
    "ProfileRequestFleetsItem": ".profile_request_fleets_item",
    "ProfileRequestIdleDuration": ".profile_request_idle_duration",
    "ProfileRequestInstancesItem": ".profile_request_instances_item",
    "ProfileRequestMaxDuration": ".profile_request_max_duration",
    "ProfileRequestMaxDurationZero": ".profile_request_max_duration_zero",
    "ProfileRequestRetry": ".profile_request_retry",
    "ProfileRequestStopDuration": ".profile_request_stop_duration",
    "ProfileRequestStopDurationZero": ".profile_request_stop_duration_zero",
    "ProfileRetryRequest": ".profile_retry_request",
    "ProfileRetryRequestDuration": ".profile_retry_request_duration",
    "PythonVersion": ".python_version",
    "RangeInt": ".range_int",
    "RangeMemory": ".range_memory",
    "RateLimitRequest": ".rate_limit_request",
    "RateLimitRequestKey": ".rate_limit_request_key",
    "RateLimitRequestKey_Header": ".rate_limit_request_key",
    "RateLimitRequestKey_IpAddress": ".rate_limit_request_key",
    "RegistryAuthRequest": ".registry_auth_request",
    "RemoteRunRepoDataRequest": ".remote_run_repo_data_request",
    "ReplicaGroupRequest": ".replica_group_request",
    "ReplicaGroupRouterConfigRequest": ".replica_group_router_config_request",
    "ReplicaGroupRouterConfigRequestType": ".replica_group_router_config_request_type",
    "RepoExistsAction": ".repo_exists_action",
    "RepoSpecRequest": ".repo_spec_request",
    "ResourcesSpecRequest": ".resources_spec_request",
    "ResourcesSpecRequestCpu": ".resources_spec_request_cpu",
    "ResourcesSpecRequestDisk": ".resources_spec_request_disk",
    "ResourcesSpecRequestGpu": ".resources_spec_request_gpu",
    "ResourcesSpecRequestMemory": ".resources_spec_request_memory",
    "ResourcesSpecRequestShmSize": ".resources_spec_request_shm_size",
    "RetryEvent": ".retry_event",
    "RunSpecRequest": ".run_spec_request",
    "RunSpecRequestConfiguration": ".run_spec_request_configuration",
    "RunSpecRequestConfiguration_DevEnvironment": ".run_spec_request_configuration",
    "RunSpecRequestConfiguration_Service": ".run_spec_request_configuration",
    "RunSpecRequestConfiguration_Task": ".run_spec_request_configuration",
    "RunSpecRequestRepoData": ".run_spec_request_repo_data",
    "RunSpecRequestRepoData_Local": ".run_spec_request_repo_data",
    "RunSpecRequestRepoData_Remote": ".run_spec_request_repo_data",
    "RunSpecRequestRepoData_Virtual": ".run_spec_request_repo_data",
    "RunpodVolumeConfigurationRequest": ".runpod_volume_configuration_request",
    "RunpodVolumeConfigurationRequestAutoCleanupDuration": ".runpod_volume_configuration_request_auto_cleanup_duration",
    "RunpodVolumeConfigurationRequestType": ".runpod_volume_configuration_request_type",
    "ScalingSpecRequest": ".scaling_spec_request",
    "ScalingSpecRequestMetric": ".scaling_spec_request_metric",
    "ScheduleRequest": ".schedule_request",
    "ScheduleRequestCron": ".schedule_request_cron",
    "ServiceConfigurationRequest": ".service_configuration_request",
    "ServiceConfigurationRequestFilesItem": ".service_configuration_request_files_item",
    "ServiceConfigurationRequestFleetsItem": ".service_configuration_request_fleets_item",
    "ServiceConfigurationRequestGateway": ".service_configuration_request_gateway",
    "ServiceConfigurationRequestHttps": ".service_configuration_request_https",
    "ServiceConfigurationRequestHttpsOne": ".service_configuration_request_https_one",
    "ServiceConfigurationRequestIdleDuration": ".service_configuration_request_idle_duration",
    "ServiceConfigurationRequestInstancesItem": ".service_configuration_request_instances_item",
    "ServiceConfigurationRequestMaxDuration": ".service_configuration_request_max_duration",
    "ServiceConfigurationRequestMaxDurationZero": ".service_configuration_request_max_duration_zero",
    "ServiceConfigurationRequestModel": ".service_configuration_request_model",
    "ServiceConfigurationRequestPort": ".service_configuration_request_port",
    "ServiceConfigurationRequestReplicas": ".service_configuration_request_replicas",
    "ServiceConfigurationRequestRetry": ".service_configuration_request_retry",
    "ServiceConfigurationRequestStopDuration": ".service_configuration_request_stop_duration",
    "ServiceConfigurationRequestStopDurationZero": ".service_configuration_request_stop_duration_zero",
    "ServiceConfigurationRequestVolumesItem": ".service_configuration_request_volumes_item",
    "SgLangGatewayRouterConfigRequest": ".sg_lang_gateway_router_config_request",
    "SgLangGatewayRouterConfigRequestPolicy": ".sg_lang_gateway_router_config_request_policy",
    "SgLangGatewayRouterConfigRequestType": ".sg_lang_gateway_router_config_request_type",
    "SgLangServiceRouterConfigRequest": ".sg_lang_service_router_config_request",
    "SgLangServiceRouterConfigRequestPolicy": ".sg_lang_service_router_config_request_policy",
    "SgLangServiceRouterConfigRequestType": ".sg_lang_service_router_config_request_type",
    "SpecApplyRequest": ".spec_apply_request",
    "SpecApplyRequestSpec": ".spec_apply_request_spec",
    "SpecApplyResponse": ".spec_apply_response",
    "SpecApplyResponseSpec": ".spec_apply_response_spec",
    "SpotPolicy": ".spot_policy",
    "SshHostParamsRequest": ".ssh_host_params_request",
    "SshHostParamsRequestBlocks": ".ssh_host_params_request_blocks",
    "SshHostParamsRequestBlocksZero": ".ssh_host_params_request_blocks_zero",
    "SshKeyRequest": ".ssh_key_request",
    "SshParamsRequest": ".ssh_params_request",
    "SshParamsRequestHostsItem": ".ssh_params_request_hosts_item",
    "SshProxyParamsRequest": ".ssh_proxy_params_request",
    "StartupOrder": ".startup_order",
    "StopCriteria": ".stop_criteria",
    "TaskConfigurationRequest": ".task_configuration_request",
    "TaskConfigurationRequestFilesItem": ".task_configuration_request_files_item",
    "TaskConfigurationRequestFleetsItem": ".task_configuration_request_fleets_item",
    "TaskConfigurationRequestIdleDuration": ".task_configuration_request_idle_duration",
    "TaskConfigurationRequestInstancesItem": ".task_configuration_request_instances_item",
    "TaskConfigurationRequestMaxDuration": ".task_configuration_request_max_duration",
    "TaskConfigurationRequestMaxDurationZero": ".task_configuration_request_max_duration_zero",
    "TaskConfigurationRequestPortsItem": ".task_configuration_request_ports_item",
    "TaskConfigurationRequestRetry": ".task_configuration_request_retry",
    "TaskConfigurationRequestStopDuration": ".task_configuration_request_stop_duration",
    "TaskConfigurationRequestStopDurationZero": ".task_configuration_request_stop_duration_zero",
    "TaskConfigurationRequestVolumesItem": ".task_configuration_request_volumes_item",
    "TgiChatModelRequest": ".tgi_chat_model_request",
    "TgiChatModelRequestFormat": ".tgi_chat_model_request_format",
    "TgiChatModelRequestType": ".tgi_chat_model_request_type",
    "UtilizationPolicyRequest": ".utilization_policy_request",
    "UtilizationPolicyRequestTimeWindow": ".utilization_policy_request_time_window",
    "ValidationError": ".validation_error",
    "ValidationErrorLocItem": ".validation_error_loc_item",
    "VastAiOfferOrder": ".vast_ai_offer_order",
    "VastAiProfileOptions": ".vast_ai_profile_options",
    "VastAiProfileOptionsType": ".vast_ai_profile_options_type",
    "VirtualRunRepoDataRequest": ".virtual_run_repo_data_request",
    "VolumeMountPointRequest": ".volume_mount_point_request",
    "VolumeMountPointRequestName": ".volume_mount_point_request_name",
    "VolumeSpecRequest": ".volume_spec_request",
    "VolumeSpecRequestConfiguration": ".volume_spec_request_configuration",
    "VolumeSpecRequestConfiguration_Aws": ".volume_spec_request_configuration",
    "VolumeSpecRequestConfiguration_Gcp": ".volume_spec_request_configuration",
    "VolumeSpecRequestConfiguration_Kubernetes": ".volume_spec_request_configuration",
    "VolumeSpecRequestConfiguration_Runpod": ".volume_spec_request_configuration",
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
    "AcceleratorVendor",
    "AcmGatewayCertificateRequest",
    "AwsVolumeConfigurationRequest",
    "AwsVolumeConfigurationRequestAutoCleanupDuration",
    "AwsVolumeConfigurationRequestType",
    "BackendType",
    "CpuArchitecture",
    "CpuSpecRequest",
    "CpuSpecRequestCount",
    "CreationPolicy",
    "DevEnvironmentConfigurationRequest",
    "DevEnvironmentConfigurationRequestFilesItem",
    "DevEnvironmentConfigurationRequestFleetsItem",
    "DevEnvironmentConfigurationRequestIde",
    "DevEnvironmentConfigurationRequestIdeOne",
    "DevEnvironmentConfigurationRequestIdeThree",
    "DevEnvironmentConfigurationRequestIdeTwo",
    "DevEnvironmentConfigurationRequestIdeZero",
    "DevEnvironmentConfigurationRequestIdleDuration",
    "DevEnvironmentConfigurationRequestInactivityDuration",
    "DevEnvironmentConfigurationRequestInactivityDurationZero",
    "DevEnvironmentConfigurationRequestInstancesItem",
    "DevEnvironmentConfigurationRequestMaxDuration",
    "DevEnvironmentConfigurationRequestMaxDurationZero",
    "DevEnvironmentConfigurationRequestPortsItem",
    "DevEnvironmentConfigurationRequestRetry",
    "DevEnvironmentConfigurationRequestStopDuration",
    "DevEnvironmentConfigurationRequestStopDurationZero",
    "DevEnvironmentConfigurationRequestVolumesItem",
    "DiskSpecRequest",
    "DiskSpecRequestSize",
    "EntityReferenceRequest",
    "Env",
    "EnvOneValue",
    "EnvSentinelRequest",
    "FileArchiveMappingRequest",
    "FilePathMappingRequest",
    "FleetConfigurationRequest",
    "FleetConfigurationRequestBlocks",
    "FleetConfigurationRequestBlocksZero",
    "FleetConfigurationRequestIdleDuration",
    "FleetConfigurationRequestNodes",
    "FleetConfigurationRequestRetry",
    "FleetConfigurationRequestType",
    "FleetInstanceSelectorRequest",
    "FleetInstanceSelectorRequestFleet",
    "FleetNodesSpecRequest",
    "FleetSpecRequest",
    "GatewayConfigurationRequest",
    "GatewayConfigurationRequestCertificate",
    "GatewayConfigurationRequestCertificate_Acm",
    "GatewayConfigurationRequestCertificate_LetsEncrypt",
    "GatewayConfigurationRequestType",
    "GatewaySpecRequest",
    "GcpVolumeConfigurationRequest",
    "GcpVolumeConfigurationRequestAutoCleanupDuration",
    "GcpVolumeConfigurationRequestType",
    "GpuSpecRequest",
    "GpuSpecRequestCount",
    "GpuSpecRequestMemory",
    "GpuSpecRequestName",
    "GpuSpecRequestTotalMemory",
    "HeaderPartitioningKeyRequest",
    "HttpHeaderSpecRequest",
    "HttpValidationError",
    "InstanceGroupPlacement",
    "InstanceHostnameSelectorRequest",
    "InstanceMountPointRequest",
    "InstanceNameSelectorRequest",
    "IpAddressPartitioningKeyRequest",
    "KubernetesVolumeConfigurationRequest",
    "KubernetesVolumeConfigurationRequestAutoCleanupDuration",
    "KubernetesVolumeConfigurationRequestType",
    "LetsEncryptGatewayCertificateRequest",
    "LocalRunRepoDataRequest",
    "OpenAiChatModelRequest",
    "OpenAiChatModelRequestFormat",
    "OpenAiChatModelRequestType",
    "PortMappingRequest",
    "ProbeConfigRequest",
    "ProbeConfigRequestInterval",
    "ProbeConfigRequestMethod",
    "ProbeConfigRequestTimeout",
    "ProbeConfigRequestType",
    "ProfileRequest",
    "ProfileRequestFleetsItem",
    "ProfileRequestIdleDuration",
    "ProfileRequestInstancesItem",
    "ProfileRequestMaxDuration",
    "ProfileRequestMaxDurationZero",
    "ProfileRequestRetry",
    "ProfileRequestStopDuration",
    "ProfileRequestStopDurationZero",
    "ProfileRetryRequest",
    "ProfileRetryRequestDuration",
    "PythonVersion",
    "RangeInt",
    "RangeMemory",
    "RateLimitRequest",
    "RateLimitRequestKey",
    "RateLimitRequestKey_Header",
    "RateLimitRequestKey_IpAddress",
    "RegistryAuthRequest",
    "RemoteRunRepoDataRequest",
    "ReplicaGroupRequest",
    "ReplicaGroupRouterConfigRequest",
    "ReplicaGroupRouterConfigRequestType",
    "RepoExistsAction",
    "RepoSpecRequest",
    "ResourcesSpecRequest",
    "ResourcesSpecRequestCpu",
    "ResourcesSpecRequestDisk",
    "ResourcesSpecRequestGpu",
    "ResourcesSpecRequestMemory",
    "ResourcesSpecRequestShmSize",
    "RetryEvent",
    "RunSpecRequest",
    "RunSpecRequestConfiguration",
    "RunSpecRequestConfiguration_DevEnvironment",
    "RunSpecRequestConfiguration_Service",
    "RunSpecRequestConfiguration_Task",
    "RunSpecRequestRepoData",
    "RunSpecRequestRepoData_Local",
    "RunSpecRequestRepoData_Remote",
    "RunSpecRequestRepoData_Virtual",
    "RunpodVolumeConfigurationRequest",
    "RunpodVolumeConfigurationRequestAutoCleanupDuration",
    "RunpodVolumeConfigurationRequestType",
    "ScalingSpecRequest",
    "ScalingSpecRequestMetric",
    "ScheduleRequest",
    "ScheduleRequestCron",
    "ServiceConfigurationRequest",
    "ServiceConfigurationRequestFilesItem",
    "ServiceConfigurationRequestFleetsItem",
    "ServiceConfigurationRequestGateway",
    "ServiceConfigurationRequestHttps",
    "ServiceConfigurationRequestHttpsOne",
    "ServiceConfigurationRequestIdleDuration",
    "ServiceConfigurationRequestInstancesItem",
    "ServiceConfigurationRequestMaxDuration",
    "ServiceConfigurationRequestMaxDurationZero",
    "ServiceConfigurationRequestModel",
    "ServiceConfigurationRequestPort",
    "ServiceConfigurationRequestReplicas",
    "ServiceConfigurationRequestRetry",
    "ServiceConfigurationRequestStopDuration",
    "ServiceConfigurationRequestStopDurationZero",
    "ServiceConfigurationRequestVolumesItem",
    "SgLangGatewayRouterConfigRequest",
    "SgLangGatewayRouterConfigRequestPolicy",
    "SgLangGatewayRouterConfigRequestType",
    "SgLangServiceRouterConfigRequest",
    "SgLangServiceRouterConfigRequestPolicy",
    "SgLangServiceRouterConfigRequestType",
    "SpecApplyRequest",
    "SpecApplyRequestSpec",
    "SpecApplyResponse",
    "SpecApplyResponseSpec",
    "SpotPolicy",
    "SshHostParamsRequest",
    "SshHostParamsRequestBlocks",
    "SshHostParamsRequestBlocksZero",
    "SshKeyRequest",
    "SshParamsRequest",
    "SshParamsRequestHostsItem",
    "SshProxyParamsRequest",
    "StartupOrder",
    "StopCriteria",
    "TaskConfigurationRequest",
    "TaskConfigurationRequestFilesItem",
    "TaskConfigurationRequestFleetsItem",
    "TaskConfigurationRequestIdleDuration",
    "TaskConfigurationRequestInstancesItem",
    "TaskConfigurationRequestMaxDuration",
    "TaskConfigurationRequestMaxDurationZero",
    "TaskConfigurationRequestPortsItem",
    "TaskConfigurationRequestRetry",
    "TaskConfigurationRequestStopDuration",
    "TaskConfigurationRequestStopDurationZero",
    "TaskConfigurationRequestVolumesItem",
    "TgiChatModelRequest",
    "TgiChatModelRequestFormat",
    "TgiChatModelRequestType",
    "UtilizationPolicyRequest",
    "UtilizationPolicyRequestTimeWindow",
    "ValidationError",
    "ValidationErrorLocItem",
    "VastAiOfferOrder",
    "VastAiProfileOptions",
    "VastAiProfileOptionsType",
    "VirtualRunRepoDataRequest",
    "VolumeMountPointRequest",
    "VolumeMountPointRequestName",
    "VolumeSpecRequest",
    "VolumeSpecRequestConfiguration",
    "VolumeSpecRequestConfiguration_Aws",
    "VolumeSpecRequestConfiguration_Gcp",
    "VolumeSpecRequestConfiguration_Kubernetes",
    "VolumeSpecRequestConfiguration_Runpod",
]
