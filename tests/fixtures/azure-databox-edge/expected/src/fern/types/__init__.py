



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .address import Address
    from .alert import Alert
    from .alert_error_details import AlertErrorDetails
    from .alert_list import AlertList
    from .alert_properties import AlertProperties
    from .alert_properties_severity import AlertPropertiesSeverity
    from .arm_base_model import ArmBaseModel
    from .asymmetric_encrypted_secret import AsymmetricEncryptedSecret
    from .asymmetric_encrypted_secret_encryption_algorithm import AsymmetricEncryptedSecretEncryptionAlgorithm
    from .authentication import Authentication
    from .azure_container_info import AzureContainerInfo
    from .azure_container_info_data_format import AzureContainerInfoDataFormat
    from .bandwidth_schedule import BandwidthSchedule
    from .bandwidth_schedule_properties import BandwidthScheduleProperties
    from .bandwidth_schedule_properties_days_item import BandwidthSchedulePropertiesDaysItem
    from .bandwidth_schedules_list import BandwidthSchedulesList
    from .client_access_right import ClientAccessRight
    from .client_access_right_access_permission import ClientAccessRightAccessPermission
    from .cloud_error import CloudError
    from .cloud_error_body import CloudErrorBody
    from .contact_details import ContactDetails
    from .data_box_edge_device import DataBoxEdgeDevice
    from .data_box_edge_device_extended_info import DataBoxEdgeDeviceExtendedInfo
    from .data_box_edge_device_extended_info_properties import DataBoxEdgeDeviceExtendedInfoProperties
    from .data_box_edge_device_list import DataBoxEdgeDeviceList
    from .data_box_edge_device_properties import DataBoxEdgeDeviceProperties
    from .data_box_edge_device_properties_configured_role_types_item import (
        DataBoxEdgeDevicePropertiesConfiguredRoleTypesItem,
    )
    from .data_box_edge_device_properties_data_box_edge_device_status import (
        DataBoxEdgeDevicePropertiesDataBoxEdgeDeviceStatus,
    )
    from .data_box_edge_device_properties_device_type import DataBoxEdgeDevicePropertiesDeviceType
    from .file_event_trigger import FileEventTrigger
    from .file_source_info import FileSourceInfo
    from .file_trigger_properties import FileTriggerProperties
    from .io_t_device_info import IoTDeviceInfo
    from .io_t_role import IoTRole
    from .io_t_role_properties import IoTRoleProperties
    from .io_t_role_properties_host_platform import IoTRolePropertiesHostPlatform
    from .io_t_role_properties_role_status import IoTRolePropertiesRoleStatus
    from .ipv4config import Ipv4Config
    from .ipv6config import Ipv6Config
    from .job import Job
    from .job_error_details import JobErrorDetails
    from .job_error_item import JobErrorItem
    from .job_properties import JobProperties
    from .job_properties_current_stage import JobPropertiesCurrentStage
    from .job_properties_job_type import JobPropertiesJobType
    from .job_status import JobStatus
    from .metric_dimension_v1 import MetricDimensionV1
    from .metric_specification_v1 import MetricSpecificationV1
    from .metric_specification_v1aggregation_type import MetricSpecificationV1AggregationType
    from .metric_specification_v1category import MetricSpecificationV1Category
    from .metric_specification_v1supported_aggregation_types_item import (
        MetricSpecificationV1SupportedAggregationTypesItem,
    )
    from .metric_specification_v1supported_time_grain_types_item import MetricSpecificationV1SupportedTimeGrainTypesItem
    from .metric_specification_v1unit import MetricSpecificationV1Unit
    from .mount_point_map import MountPointMap
    from .mount_point_map_role_type import MountPointMapRoleType
    from .network_adapter import NetworkAdapter
    from .network_adapter_dhcp_status import NetworkAdapterDhcpStatus
    from .network_adapter_position import NetworkAdapterPosition
    from .network_adapter_position_network_group import NetworkAdapterPositionNetworkGroup
    from .network_adapter_rdma_status import NetworkAdapterRdmaStatus
    from .network_adapter_status import NetworkAdapterStatus
    from .network_settings import NetworkSettings
    from .network_settings_properties import NetworkSettingsProperties
    from .oauth_scope import OauthScope
    from .operation import Operation
    from .operation_display import OperationDisplay
    from .operation_properties import OperationProperties
    from .operations_list import OperationsList
    from .order import Order
    from .order_list import OrderList
    from .order_properties import OrderProperties
    from .order_status import OrderStatus
    from .order_status_status import OrderStatusStatus
    from .periodic_timer_event_trigger import PeriodicTimerEventTrigger
    from .periodic_timer_properties import PeriodicTimerProperties
    from .periodic_timer_source_info import PeriodicTimerSourceInfo
    from .raw_certificate_data import RawCertificateData
    from .raw_certificate_data_authentication_type import RawCertificateDataAuthenticationType
    from .refresh_details import RefreshDetails
    from .role import Role
    from .role_kind import RoleKind
    from .role_list import RoleList
    from .role_sink_info import RoleSinkInfo
    from .security_settings_properties import SecuritySettingsProperties
    from .service_specification import ServiceSpecification
    from .share import Share
    from .share_access_right import ShareAccessRight
    from .share_access_right_access_type import ShareAccessRightAccessType
    from .share_list import ShareList
    from .share_properties import ShareProperties
    from .share_properties_access_protocol import SharePropertiesAccessProtocol
    from .share_properties_data_policy import SharePropertiesDataPolicy
    from .share_properties_monitoring_status import SharePropertiesMonitoringStatus
    from .share_properties_share_status import SharePropertiesShareStatus
    from .sku import Sku
    from .sku_name import SkuName
    from .sku_tier import SkuTier
    from .storage_account_credential import StorageAccountCredential
    from .storage_account_credential_list import StorageAccountCredentialList
    from .storage_account_credential_properties import StorageAccountCredentialProperties
    from .storage_account_credential_properties_account_type import StorageAccountCredentialPropertiesAccountType
    from .storage_account_credential_properties_ssl_status import StorageAccountCredentialPropertiesSslStatus
    from .symmetric_key import SymmetricKey
    from .tracking_info import TrackingInfo
    from .trigger import Trigger
    from .trigger_kind import TriggerKind
    from .trigger_list import TriggerList
    from .update_download_progress import UpdateDownloadProgress
    from .update_download_progress_download_phase import UpdateDownloadProgressDownloadPhase
    from .update_install_progress import UpdateInstallProgress
    from .update_summary import UpdateSummary
    from .update_summary_properties import UpdateSummaryProperties
    from .update_summary_properties_ongoing_update_operation import UpdateSummaryPropertiesOngoingUpdateOperation
    from .update_summary_properties_reboot_behavior import UpdateSummaryPropertiesRebootBehavior
    from .upload_certificate_response import UploadCertificateResponse
    from .upload_certificate_response_auth_type import UploadCertificateResponseAuthType
    from .user import User
    from .user_access_right import UserAccessRight
    from .user_access_right_access_type import UserAccessRightAccessType
    from .user_list import UserList
    from .user_properties import UserProperties
_dynamic_imports: typing.Dict[str, str] = {
    "Address": ".address",
    "Alert": ".alert",
    "AlertErrorDetails": ".alert_error_details",
    "AlertList": ".alert_list",
    "AlertProperties": ".alert_properties",
    "AlertPropertiesSeverity": ".alert_properties_severity",
    "ArmBaseModel": ".arm_base_model",
    "AsymmetricEncryptedSecret": ".asymmetric_encrypted_secret",
    "AsymmetricEncryptedSecretEncryptionAlgorithm": ".asymmetric_encrypted_secret_encryption_algorithm",
    "Authentication": ".authentication",
    "AzureContainerInfo": ".azure_container_info",
    "AzureContainerInfoDataFormat": ".azure_container_info_data_format",
    "BandwidthSchedule": ".bandwidth_schedule",
    "BandwidthScheduleProperties": ".bandwidth_schedule_properties",
    "BandwidthSchedulePropertiesDaysItem": ".bandwidth_schedule_properties_days_item",
    "BandwidthSchedulesList": ".bandwidth_schedules_list",
    "ClientAccessRight": ".client_access_right",
    "ClientAccessRightAccessPermission": ".client_access_right_access_permission",
    "CloudError": ".cloud_error",
    "CloudErrorBody": ".cloud_error_body",
    "ContactDetails": ".contact_details",
    "DataBoxEdgeDevice": ".data_box_edge_device",
    "DataBoxEdgeDeviceExtendedInfo": ".data_box_edge_device_extended_info",
    "DataBoxEdgeDeviceExtendedInfoProperties": ".data_box_edge_device_extended_info_properties",
    "DataBoxEdgeDeviceList": ".data_box_edge_device_list",
    "DataBoxEdgeDeviceProperties": ".data_box_edge_device_properties",
    "DataBoxEdgeDevicePropertiesConfiguredRoleTypesItem": ".data_box_edge_device_properties_configured_role_types_item",
    "DataBoxEdgeDevicePropertiesDataBoxEdgeDeviceStatus": ".data_box_edge_device_properties_data_box_edge_device_status",
    "DataBoxEdgeDevicePropertiesDeviceType": ".data_box_edge_device_properties_device_type",
    "FileEventTrigger": ".file_event_trigger",
    "FileSourceInfo": ".file_source_info",
    "FileTriggerProperties": ".file_trigger_properties",
    "IoTDeviceInfo": ".io_t_device_info",
    "IoTRole": ".io_t_role",
    "IoTRoleProperties": ".io_t_role_properties",
    "IoTRolePropertiesHostPlatform": ".io_t_role_properties_host_platform",
    "IoTRolePropertiesRoleStatus": ".io_t_role_properties_role_status",
    "Ipv4Config": ".ipv4config",
    "Ipv6Config": ".ipv6config",
    "Job": ".job",
    "JobErrorDetails": ".job_error_details",
    "JobErrorItem": ".job_error_item",
    "JobProperties": ".job_properties",
    "JobPropertiesCurrentStage": ".job_properties_current_stage",
    "JobPropertiesJobType": ".job_properties_job_type",
    "JobStatus": ".job_status",
    "MetricDimensionV1": ".metric_dimension_v1",
    "MetricSpecificationV1": ".metric_specification_v1",
    "MetricSpecificationV1AggregationType": ".metric_specification_v1aggregation_type",
    "MetricSpecificationV1Category": ".metric_specification_v1category",
    "MetricSpecificationV1SupportedAggregationTypesItem": ".metric_specification_v1supported_aggregation_types_item",
    "MetricSpecificationV1SupportedTimeGrainTypesItem": ".metric_specification_v1supported_time_grain_types_item",
    "MetricSpecificationV1Unit": ".metric_specification_v1unit",
    "MountPointMap": ".mount_point_map",
    "MountPointMapRoleType": ".mount_point_map_role_type",
    "NetworkAdapter": ".network_adapter",
    "NetworkAdapterDhcpStatus": ".network_adapter_dhcp_status",
    "NetworkAdapterPosition": ".network_adapter_position",
    "NetworkAdapterPositionNetworkGroup": ".network_adapter_position_network_group",
    "NetworkAdapterRdmaStatus": ".network_adapter_rdma_status",
    "NetworkAdapterStatus": ".network_adapter_status",
    "NetworkSettings": ".network_settings",
    "NetworkSettingsProperties": ".network_settings_properties",
    "OauthScope": ".oauth_scope",
    "Operation": ".operation",
    "OperationDisplay": ".operation_display",
    "OperationProperties": ".operation_properties",
    "OperationsList": ".operations_list",
    "Order": ".order",
    "OrderList": ".order_list",
    "OrderProperties": ".order_properties",
    "OrderStatus": ".order_status",
    "OrderStatusStatus": ".order_status_status",
    "PeriodicTimerEventTrigger": ".periodic_timer_event_trigger",
    "PeriodicTimerProperties": ".periodic_timer_properties",
    "PeriodicTimerSourceInfo": ".periodic_timer_source_info",
    "RawCertificateData": ".raw_certificate_data",
    "RawCertificateDataAuthenticationType": ".raw_certificate_data_authentication_type",
    "RefreshDetails": ".refresh_details",
    "Role": ".role",
    "RoleKind": ".role_kind",
    "RoleList": ".role_list",
    "RoleSinkInfo": ".role_sink_info",
    "SecuritySettingsProperties": ".security_settings_properties",
    "ServiceSpecification": ".service_specification",
    "Share": ".share",
    "ShareAccessRight": ".share_access_right",
    "ShareAccessRightAccessType": ".share_access_right_access_type",
    "ShareList": ".share_list",
    "ShareProperties": ".share_properties",
    "SharePropertiesAccessProtocol": ".share_properties_access_protocol",
    "SharePropertiesDataPolicy": ".share_properties_data_policy",
    "SharePropertiesMonitoringStatus": ".share_properties_monitoring_status",
    "SharePropertiesShareStatus": ".share_properties_share_status",
    "Sku": ".sku",
    "SkuName": ".sku_name",
    "SkuTier": ".sku_tier",
    "StorageAccountCredential": ".storage_account_credential",
    "StorageAccountCredentialList": ".storage_account_credential_list",
    "StorageAccountCredentialProperties": ".storage_account_credential_properties",
    "StorageAccountCredentialPropertiesAccountType": ".storage_account_credential_properties_account_type",
    "StorageAccountCredentialPropertiesSslStatus": ".storage_account_credential_properties_ssl_status",
    "SymmetricKey": ".symmetric_key",
    "TrackingInfo": ".tracking_info",
    "Trigger": ".trigger",
    "TriggerKind": ".trigger_kind",
    "TriggerList": ".trigger_list",
    "UpdateDownloadProgress": ".update_download_progress",
    "UpdateDownloadProgressDownloadPhase": ".update_download_progress_download_phase",
    "UpdateInstallProgress": ".update_install_progress",
    "UpdateSummary": ".update_summary",
    "UpdateSummaryProperties": ".update_summary_properties",
    "UpdateSummaryPropertiesOngoingUpdateOperation": ".update_summary_properties_ongoing_update_operation",
    "UpdateSummaryPropertiesRebootBehavior": ".update_summary_properties_reboot_behavior",
    "UploadCertificateResponse": ".upload_certificate_response",
    "UploadCertificateResponseAuthType": ".upload_certificate_response_auth_type",
    "User": ".user",
    "UserAccessRight": ".user_access_right",
    "UserAccessRightAccessType": ".user_access_right_access_type",
    "UserList": ".user_list",
    "UserProperties": ".user_properties",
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
    "Alert",
    "AlertErrorDetails",
    "AlertList",
    "AlertProperties",
    "AlertPropertiesSeverity",
    "ArmBaseModel",
    "AsymmetricEncryptedSecret",
    "AsymmetricEncryptedSecretEncryptionAlgorithm",
    "Authentication",
    "AzureContainerInfo",
    "AzureContainerInfoDataFormat",
    "BandwidthSchedule",
    "BandwidthScheduleProperties",
    "BandwidthSchedulePropertiesDaysItem",
    "BandwidthSchedulesList",
    "ClientAccessRight",
    "ClientAccessRightAccessPermission",
    "CloudError",
    "CloudErrorBody",
    "ContactDetails",
    "DataBoxEdgeDevice",
    "DataBoxEdgeDeviceExtendedInfo",
    "DataBoxEdgeDeviceExtendedInfoProperties",
    "DataBoxEdgeDeviceList",
    "DataBoxEdgeDeviceProperties",
    "DataBoxEdgeDevicePropertiesConfiguredRoleTypesItem",
    "DataBoxEdgeDevicePropertiesDataBoxEdgeDeviceStatus",
    "DataBoxEdgeDevicePropertiesDeviceType",
    "FileEventTrigger",
    "FileSourceInfo",
    "FileTriggerProperties",
    "IoTDeviceInfo",
    "IoTRole",
    "IoTRoleProperties",
    "IoTRolePropertiesHostPlatform",
    "IoTRolePropertiesRoleStatus",
    "Ipv4Config",
    "Ipv6Config",
    "Job",
    "JobErrorDetails",
    "JobErrorItem",
    "JobProperties",
    "JobPropertiesCurrentStage",
    "JobPropertiesJobType",
    "JobStatus",
    "MetricDimensionV1",
    "MetricSpecificationV1",
    "MetricSpecificationV1AggregationType",
    "MetricSpecificationV1Category",
    "MetricSpecificationV1SupportedAggregationTypesItem",
    "MetricSpecificationV1SupportedTimeGrainTypesItem",
    "MetricSpecificationV1Unit",
    "MountPointMap",
    "MountPointMapRoleType",
    "NetworkAdapter",
    "NetworkAdapterDhcpStatus",
    "NetworkAdapterPosition",
    "NetworkAdapterPositionNetworkGroup",
    "NetworkAdapterRdmaStatus",
    "NetworkAdapterStatus",
    "NetworkSettings",
    "NetworkSettingsProperties",
    "OauthScope",
    "Operation",
    "OperationDisplay",
    "OperationProperties",
    "OperationsList",
    "Order",
    "OrderList",
    "OrderProperties",
    "OrderStatus",
    "OrderStatusStatus",
    "PeriodicTimerEventTrigger",
    "PeriodicTimerProperties",
    "PeriodicTimerSourceInfo",
    "RawCertificateData",
    "RawCertificateDataAuthenticationType",
    "RefreshDetails",
    "Role",
    "RoleKind",
    "RoleList",
    "RoleSinkInfo",
    "SecuritySettingsProperties",
    "ServiceSpecification",
    "Share",
    "ShareAccessRight",
    "ShareAccessRightAccessType",
    "ShareList",
    "ShareProperties",
    "SharePropertiesAccessProtocol",
    "SharePropertiesDataPolicy",
    "SharePropertiesMonitoringStatus",
    "SharePropertiesShareStatus",
    "Sku",
    "SkuName",
    "SkuTier",
    "StorageAccountCredential",
    "StorageAccountCredentialList",
    "StorageAccountCredentialProperties",
    "StorageAccountCredentialPropertiesAccountType",
    "StorageAccountCredentialPropertiesSslStatus",
    "SymmetricKey",
    "TrackingInfo",
    "Trigger",
    "TriggerKind",
    "TriggerList",
    "UpdateDownloadProgress",
    "UpdateDownloadProgressDownloadPhase",
    "UpdateInstallProgress",
    "UpdateSummary",
    "UpdateSummaryProperties",
    "UpdateSummaryPropertiesOngoingUpdateOperation",
    "UpdateSummaryPropertiesRebootBehavior",
    "UploadCertificateResponse",
    "UploadCertificateResponseAuthType",
    "User",
    "UserAccessRight",
    "UserAccessRightAccessType",
    "UserList",
    "UserProperties",
]
