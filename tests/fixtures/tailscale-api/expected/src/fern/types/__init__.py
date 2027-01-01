



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .allowed_node_attributes import AllowedNodeAttributes
    from .aws_external_id import AwsExternalId
    from .configuration_audit_log import ConfigurationAuditLog
    from .configuration_audit_log_action import ConfigurationAuditLogAction
    from .configuration_audit_log_actor import ConfigurationAuditLogActor
    from .configuration_audit_log_actor_type import ConfigurationAuditLogActorType
    from .configuration_audit_log_new import ConfigurationAuditLogNew
    from .configuration_audit_log_old import ConfigurationAuditLogOld
    from .configuration_audit_log_origin import ConfigurationAuditLogOrigin
    from .configuration_audit_log_target import ConfigurationAuditLogTarget
    from .configuration_audit_log_target_property import ConfigurationAuditLogTargetProperty
    from .configuration_audit_log_target_type import ConfigurationAuditLogTargetType
    from .configuration_audit_log_type import ConfigurationAuditLogType
    from .connection_counts import ConnectionCounts
    from .connection_counts_proto import ConnectionCountsProto
    from .contact import Contact
    from .description import Description
    from .device import Device
    from .device_client_connectivity import DeviceClientConnectivity
    from .device_client_connectivity_client_supports import DeviceClientConnectivityClientSupports
    from .device_client_connectivity_latency_value import DeviceClientConnectivityLatencyValue
    from .device_distro import DeviceDistro
    from .device_invite import DeviceInvite
    from .device_invite_accepted_by import DeviceInviteAcceptedBy
    from .device_posture_attributes import DevicePostureAttributes
    from .device_posture_attributes_attributes_value import DevicePostureAttributesAttributesValue
    from .device_posture_identity import DevicePostureIdentity
    from .device_routes import DeviceRoutes
    from .dns_configuration import DnsConfiguration
    from .dns_configuration_preferences import DnsConfigurationPreferences
    from .dns_configuration_resolver import DnsConfigurationResolver
    from .dns_preferences import DnsPreferences
    from .dns_search_paths import DnsSearchPaths
    from .error import Error
    from .key import Key
    from .key_capabilities import KeyCapabilities
    from .key_capabilities_devices import KeyCapabilitiesDevices
    from .key_capabilities_devices_create import KeyCapabilitiesDevicesCreate
    from .key_key_type import KeyKeyType
    from .log_type import LogType
    from .logstream_endpoint_configuration import LogstreamEndpointConfiguration
    from .logstream_endpoint_configuration_compression_format import LogstreamEndpointConfigurationCompressionFormat
    from .logstream_endpoint_configuration_destination_type import LogstreamEndpointConfigurationDestinationType
    from .logstream_endpoint_configuration_s3authentication_type import (
        LogstreamEndpointConfigurationS3AuthenticationType,
    )
    from .logstream_endpoint_publishing_status import LogstreamEndpointPublishingStatus
    from .name import Name
    from .network_flow_log import NetworkFlowLog
    from .o_auth_app import OAuthApp
    from .posture_integration import PostureIntegration
    from .posture_integration_provider import PostureIntegrationProvider
    from .posture_integration_status import PostureIntegrationStatus
    from .provider_type import ProviderType
    from .redirect_ur_is import RedirectUrIs
    from .scopes import Scopes
    from .service_host_info import ServiceHostInfo
    from .service_host_info_approval_level import ServiceHostInfoApprovalLevel
    from .split_dns import SplitDns
    from .subscriptions import Subscriptions
    from .subscriptions_item import SubscriptionsItem
    from .tailnet_settings import TailnetSettings
    from .tailnet_settings_users_role_allowed_to_join_external_tailnets import (
        TailnetSettingsUsersRoleAllowedToJoinExternalTailnets,
    )
    from .unprocessable_entity_error_body import UnprocessableEntityErrorBody
    from .user import User
    from .user_invite import UserInvite
    from .user_invite_role import UserInviteRole
    from .user_role import UserRole
    from .user_status import UserStatus
    from .user_type import UserType
    from .vip_service_approval import VipServiceApproval
    from .vip_service_info import VipServiceInfo
    from .webhook import Webhook
    from .webhook_provider_type import WebhookProviderType
    from .webhook_subscriptions_item import WebhookSubscriptionsItem
_dynamic_imports: typing.Dict[str, str] = {
    "AllowedNodeAttributes": ".allowed_node_attributes",
    "AwsExternalId": ".aws_external_id",
    "ConfigurationAuditLog": ".configuration_audit_log",
    "ConfigurationAuditLogAction": ".configuration_audit_log_action",
    "ConfigurationAuditLogActor": ".configuration_audit_log_actor",
    "ConfigurationAuditLogActorType": ".configuration_audit_log_actor_type",
    "ConfigurationAuditLogNew": ".configuration_audit_log_new",
    "ConfigurationAuditLogOld": ".configuration_audit_log_old",
    "ConfigurationAuditLogOrigin": ".configuration_audit_log_origin",
    "ConfigurationAuditLogTarget": ".configuration_audit_log_target",
    "ConfigurationAuditLogTargetProperty": ".configuration_audit_log_target_property",
    "ConfigurationAuditLogTargetType": ".configuration_audit_log_target_type",
    "ConfigurationAuditLogType": ".configuration_audit_log_type",
    "ConnectionCounts": ".connection_counts",
    "ConnectionCountsProto": ".connection_counts_proto",
    "Contact": ".contact",
    "Description": ".description",
    "Device": ".device",
    "DeviceClientConnectivity": ".device_client_connectivity",
    "DeviceClientConnectivityClientSupports": ".device_client_connectivity_client_supports",
    "DeviceClientConnectivityLatencyValue": ".device_client_connectivity_latency_value",
    "DeviceDistro": ".device_distro",
    "DeviceInvite": ".device_invite",
    "DeviceInviteAcceptedBy": ".device_invite_accepted_by",
    "DevicePostureAttributes": ".device_posture_attributes",
    "DevicePostureAttributesAttributesValue": ".device_posture_attributes_attributes_value",
    "DevicePostureIdentity": ".device_posture_identity",
    "DeviceRoutes": ".device_routes",
    "DnsConfiguration": ".dns_configuration",
    "DnsConfigurationPreferences": ".dns_configuration_preferences",
    "DnsConfigurationResolver": ".dns_configuration_resolver",
    "DnsPreferences": ".dns_preferences",
    "DnsSearchPaths": ".dns_search_paths",
    "Error": ".error",
    "Key": ".key",
    "KeyCapabilities": ".key_capabilities",
    "KeyCapabilitiesDevices": ".key_capabilities_devices",
    "KeyCapabilitiesDevicesCreate": ".key_capabilities_devices_create",
    "KeyKeyType": ".key_key_type",
    "LogType": ".log_type",
    "LogstreamEndpointConfiguration": ".logstream_endpoint_configuration",
    "LogstreamEndpointConfigurationCompressionFormat": ".logstream_endpoint_configuration_compression_format",
    "LogstreamEndpointConfigurationDestinationType": ".logstream_endpoint_configuration_destination_type",
    "LogstreamEndpointConfigurationS3AuthenticationType": ".logstream_endpoint_configuration_s3authentication_type",
    "LogstreamEndpointPublishingStatus": ".logstream_endpoint_publishing_status",
    "Name": ".name",
    "NetworkFlowLog": ".network_flow_log",
    "OAuthApp": ".o_auth_app",
    "PostureIntegration": ".posture_integration",
    "PostureIntegrationProvider": ".posture_integration_provider",
    "PostureIntegrationStatus": ".posture_integration_status",
    "ProviderType": ".provider_type",
    "RedirectUrIs": ".redirect_ur_is",
    "Scopes": ".scopes",
    "ServiceHostInfo": ".service_host_info",
    "ServiceHostInfoApprovalLevel": ".service_host_info_approval_level",
    "SplitDns": ".split_dns",
    "Subscriptions": ".subscriptions",
    "SubscriptionsItem": ".subscriptions_item",
    "TailnetSettings": ".tailnet_settings",
    "TailnetSettingsUsersRoleAllowedToJoinExternalTailnets": ".tailnet_settings_users_role_allowed_to_join_external_tailnets",
    "UnprocessableEntityErrorBody": ".unprocessable_entity_error_body",
    "User": ".user",
    "UserInvite": ".user_invite",
    "UserInviteRole": ".user_invite_role",
    "UserRole": ".user_role",
    "UserStatus": ".user_status",
    "UserType": ".user_type",
    "VipServiceApproval": ".vip_service_approval",
    "VipServiceInfo": ".vip_service_info",
    "Webhook": ".webhook",
    "WebhookProviderType": ".webhook_provider_type",
    "WebhookSubscriptionsItem": ".webhook_subscriptions_item",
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
    "AllowedNodeAttributes",
    "AwsExternalId",
    "ConfigurationAuditLog",
    "ConfigurationAuditLogAction",
    "ConfigurationAuditLogActor",
    "ConfigurationAuditLogActorType",
    "ConfigurationAuditLogNew",
    "ConfigurationAuditLogOld",
    "ConfigurationAuditLogOrigin",
    "ConfigurationAuditLogTarget",
    "ConfigurationAuditLogTargetProperty",
    "ConfigurationAuditLogTargetType",
    "ConfigurationAuditLogType",
    "ConnectionCounts",
    "ConnectionCountsProto",
    "Contact",
    "Description",
    "Device",
    "DeviceClientConnectivity",
    "DeviceClientConnectivityClientSupports",
    "DeviceClientConnectivityLatencyValue",
    "DeviceDistro",
    "DeviceInvite",
    "DeviceInviteAcceptedBy",
    "DevicePostureAttributes",
    "DevicePostureAttributesAttributesValue",
    "DevicePostureIdentity",
    "DeviceRoutes",
    "DnsConfiguration",
    "DnsConfigurationPreferences",
    "DnsConfigurationResolver",
    "DnsPreferences",
    "DnsSearchPaths",
    "Error",
    "Key",
    "KeyCapabilities",
    "KeyCapabilitiesDevices",
    "KeyCapabilitiesDevicesCreate",
    "KeyKeyType",
    "LogType",
    "LogstreamEndpointConfiguration",
    "LogstreamEndpointConfigurationCompressionFormat",
    "LogstreamEndpointConfigurationDestinationType",
    "LogstreamEndpointConfigurationS3AuthenticationType",
    "LogstreamEndpointPublishingStatus",
    "Name",
    "NetworkFlowLog",
    "OAuthApp",
    "PostureIntegration",
    "PostureIntegrationProvider",
    "PostureIntegrationStatus",
    "ProviderType",
    "RedirectUrIs",
    "Scopes",
    "ServiceHostInfo",
    "ServiceHostInfoApprovalLevel",
    "SplitDns",
    "Subscriptions",
    "SubscriptionsItem",
    "TailnetSettings",
    "TailnetSettingsUsersRoleAllowedToJoinExternalTailnets",
    "UnprocessableEntityErrorBody",
    "User",
    "UserInvite",
    "UserInviteRole",
    "UserRole",
    "UserStatus",
    "UserType",
    "VipServiceApproval",
    "VipServiceInfo",
    "Webhook",
    "WebhookProviderType",
    "WebhookSubscriptionsItem",
]
