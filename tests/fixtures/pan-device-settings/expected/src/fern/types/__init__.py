



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .authentication_settings import AuthenticationSettings
    from .authentication_settings_authentication import AuthenticationSettingsAuthentication
    from .authentication_settings_device import AuthenticationSettingsDevice
    from .authentication_settings_folder import AuthenticationSettingsFolder
    from .authentication_settings_snippet import AuthenticationSettingsSnippet
    from .autoscale import Autoscale
    from .autoscale_device import AutoscaleDevice
    from .autoscale_folder import AutoscaleFolder
    from .autoscale_snippet import AutoscaleSnippet
    from .aws_cloudwatch import AwsCloudwatch
    from .azure_advanced_metrics import AzureAdvancedMetrics
    from .content_cloud_settings import ContentCloudSettings
    from .content_cloud_settings_device import ContentCloudSettingsDevice
    from .content_cloud_settings_folder import ContentCloudSettingsFolder
    from .content_cloud_settings_hawkeye import ContentCloudSettingsHawkeye
    from .content_cloud_settings_hawkeye_conn_pool_settings import ContentCloudSettingsHawkeyeConnPoolSettings
    from .content_cloud_settings_hawkeye_pae_discovery import ContentCloudSettingsHawkeyePaeDiscovery
    from .content_cloud_settings_snippet import ContentCloudSettingsSnippet
    from .content_id_settings import ContentIdSettings
    from .content_id_settings_content_id import ContentIdSettingsContentId
    from .content_id_settings_content_id_application import ContentIdSettingsContentIdApplication
    from .content_id_settings_device import ContentIdSettingsDevice
    from .content_id_settings_folder import ContentIdSettingsFolder
    from .content_id_settings_snippet import ContentIdSettingsSnippet
    from .device_context_segment_association import DeviceContextSegmentAssociation
    from .device_context_segment_association_device import DeviceContextSegmentAssociationDevice
    from .device_context_segment_association_folder import DeviceContextSegmentAssociationFolder
    from .device_context_segment_association_snippet import DeviceContextSegmentAssociationSnippet
    from .device_redistribution_collector import DeviceRedistributionCollector
    from .device_redistribution_collector_device import DeviceRedistributionCollectorDevice
    from .device_redistribution_collector_folder import DeviceRedistributionCollectorFolder
    from .device_redistribution_collector_redistribution_collector import (
        DeviceRedistributionCollectorRedistributionCollector,
    )
    from .device_redistribution_collector_snippet import DeviceRedistributionCollectorSnippet
    from .error_detail_cause_info import ErrorDetailCauseInfo
    from .error_detail_cause_infos import ErrorDetailCauseInfos
    from .gcp_cloudwatch import GcpCloudwatch
    from .general_settings import GeneralSettings
    from .general_settings_device import GeneralSettingsDevice
    from .general_settings_folder import GeneralSettingsFolder
    from .general_settings_general import GeneralSettingsGeneral
    from .general_settings_general_geo_location import GeneralSettingsGeneralGeoLocation
    from .general_settings_general_locale import GeneralSettingsGeneralLocale
    from .general_settings_general_setting import GeneralSettingsGeneralSetting
    from .general_settings_general_setting_management import GeneralSettingsGeneralSettingManagement
    from .general_settings_snippet import GeneralSettingsSnippet
    from .generic_error import GenericError
    from .ha_configurations import HaConfigurations
    from .ha_configurations_autocomplete import HaConfigurationsAutocomplete
    from .ha_configurations_autocomplete_data_item import HaConfigurationsAutocompleteDataItem
    from .ha_configurations_group import HaConfigurationsGroup
    from .ha_configurations_group_configuration_synchronization import HaConfigurationsGroupConfigurationSynchronization
    from .ha_configurations_group_election_option import HaConfigurationsGroupElectionOption
    from .ha_configurations_group_election_option_ha_role import HaConfigurationsGroupElectionOptionHaRole
    from .ha_configurations_group_election_option_timers import HaConfigurationsGroupElectionOptionTimers
    from .ha_configurations_group_election_option_timers_advanced import (
        HaConfigurationsGroupElectionOptionTimersAdvanced,
    )
    from .ha_configurations_group_ha import HaConfigurationsGroupHa
    from .ha_configurations_group_mode import HaConfigurationsGroupMode
    from .ha_configurations_group_mode_active_active import HaConfigurationsGroupModeActiveActive
    from .ha_configurations_group_mode_active_active_device_id import HaConfigurationsGroupModeActiveActiveDeviceId
    from .ha_configurations_group_mode_active_active_network_configuration import (
        HaConfigurationsGroupModeActiveActiveNetworkConfiguration,
    )
    from .ha_configurations_group_mode_active_active_network_configuration_sync import (
        HaConfigurationsGroupModeActiveActiveNetworkConfigurationSync,
    )
    from .ha_configurations_group_mode_active_active_network_configuration_sync_logical_router import (
        HaConfigurationsGroupModeActiveActiveNetworkConfigurationSyncLogicalRouter,
    )
    from .ha_configurations_group_mode_active_active_network_configuration_sync_qos import (
        HaConfigurationsGroupModeActiveActiveNetworkConfigurationSyncQos,
    )
    from .ha_configurations_group_mode_active_active_session_owner_selection import (
        HaConfigurationsGroupModeActiveActiveSessionOwnerSelection,
    )
    from .ha_configurations_group_mode_active_active_virtual_address_item import (
        HaConfigurationsGroupModeActiveActiveVirtualAddressItem,
    )
    from .ha_configurations_group_mode_active_active_virtual_address_item_ip_item import (
        HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpItem,
    )
    from .ha_configurations_group_mode_active_active_virtual_address_item_ip_item_floating import (
        HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpItemFloating,
    )
    from .ha_configurations_group_mode_active_active_virtual_address_item_ip_item_floating_device_priority import (
        HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpItemFloatingDevicePriority,
    )
    from .ha_configurations_group_mode_active_active_virtual_address_item_ipv6item import (
        HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpv6Item,
    )
    from .ha_configurations_group_mode_active_active_virtual_address_item_ipv6item_floating import (
        HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpv6ItemFloating,
    )
    from .ha_configurations_group_mode_active_active_virtual_address_item_ipv6item_floating_device_priority import (
        HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpv6ItemFloatingDevicePriority,
    )
    from .ha_configurations_group_mode_active_passive import HaConfigurationsGroupModeActivePassive
    from .ha_configurations_group_mode_active_passive_passive_link_state import (
        HaConfigurationsGroupModeActivePassivePassiveLinkState,
    )
    from .ha_configurations_group_monitoring import HaConfigurationsGroupMonitoring
    from .ha_configurations_group_monitoring_link_monitoring import HaConfigurationsGroupMonitoringLinkMonitoring
    from .ha_configurations_group_monitoring_link_monitoring_failure_condition import (
        HaConfigurationsGroupMonitoringLinkMonitoringFailureCondition,
    )
    from .ha_configurations_group_monitoring_link_monitoring_link_group_item import (
        HaConfigurationsGroupMonitoringLinkMonitoringLinkGroupItem,
    )
    from .ha_configurations_group_monitoring_link_monitoring_link_group_item_failure_condition import (
        HaConfigurationsGroupMonitoringLinkMonitoringLinkGroupItemFailureCondition,
    )
    from .ha_configurations_group_monitoring_path_monitoring import HaConfigurationsGroupMonitoringPathMonitoring
    from .ha_configurations_group_monitoring_path_monitoring_failure_condition import (
        HaConfigurationsGroupMonitoringPathMonitoringFailureCondition,
    )
    from .ha_configurations_group_monitoring_path_monitoring_path_group import (
        HaConfigurationsGroupMonitoringPathMonitoringPathGroup,
    )
    from .ha_configurations_group_monitoring_path_monitoring_path_group_logical_router_item import (
        HaConfigurationsGroupMonitoringPathMonitoringPathGroupLogicalRouterItem,
    )
    from .ha_configurations_group_monitoring_path_monitoring_path_group_logical_router_item_destination_ip_group_item import (
        HaConfigurationsGroupMonitoringPathMonitoringPathGroupLogicalRouterItemDestinationIpGroupItem,
    )
    from .ha_configurations_group_monitoring_path_monitoring_path_group_logical_router_item_destination_ip_group_item_failure_condition import (
        HaConfigurationsGroupMonitoringPathMonitoringPathGroupLogicalRouterItemDestinationIpGroupItemFailureCondition,
    )
    from .ha_configurations_group_monitoring_path_monitoring_path_group_logical_router_item_failure_condition import (
        HaConfigurationsGroupMonitoringPathMonitoringPathGroupLogicalRouterItemFailureCondition,
    )
    from .ha_configurations_group_monitoring_path_monitoring_path_group_vlan_item import (
        HaConfigurationsGroupMonitoringPathMonitoringPathGroupVlanItem,
    )
    from .ha_configurations_group_monitoring_path_monitoring_path_group_vlan_item_destination_ip_group_item import (
        HaConfigurationsGroupMonitoringPathMonitoringPathGroupVlanItemDestinationIpGroupItem,
    )
    from .ha_configurations_group_monitoring_path_monitoring_path_group_vlan_item_destination_ip_group_item_failure_condition import (
        HaConfigurationsGroupMonitoringPathMonitoringPathGroupVlanItemDestinationIpGroupItemFailureCondition,
    )
    from .ha_configurations_group_monitoring_path_monitoring_path_group_vlan_item_failure_condition import (
        HaConfigurationsGroupMonitoringPathMonitoringPathGroupVlanItemFailureCondition,
    )
    from .ha_configurations_group_state_synchronization import HaConfigurationsGroupStateSynchronization
    from .ha_configurations_group_state_synchronization_ha2keep_alive import (
        HaConfigurationsGroupStateSynchronizationHa2KeepAlive,
    )
    from .ha_configurations_group_state_synchronization_ha2keep_alive_action import (
        HaConfigurationsGroupStateSynchronizationHa2KeepAliveAction,
    )
    from .ha_configurations_group_state_synchronization_transport import (
        HaConfigurationsGroupStateSynchronizationTransport,
    )
    from .ha_configurations_interface import HaConfigurationsInterface
    from .ha_configurations_interface_ha1 import HaConfigurationsInterfaceHa1
    from .ha_configurations_interface_ha1backup import HaConfigurationsInterfaceHa1Backup
    from .ha_configurations_interface_ha1backup_link_duplex import HaConfigurationsInterfaceHa1BackupLinkDuplex
    from .ha_configurations_interface_ha1backup_link_speed import HaConfigurationsInterfaceHa1BackupLinkSpeed
    from .ha_configurations_interface_ha1encryption import HaConfigurationsInterfaceHa1Encryption
    from .ha_configurations_interface_ha1link_duplex import HaConfigurationsInterfaceHa1LinkDuplex
    from .ha_configurations_interface_ha1link_speed import HaConfigurationsInterfaceHa1LinkSpeed
    from .ha_configurations_interface_ha2 import HaConfigurationsInterfaceHa2
    from .ha_configurations_interface_ha2backup import HaConfigurationsInterfaceHa2Backup
    from .ha_configurations_interface_ha2backup_link_duplex import HaConfigurationsInterfaceHa2BackupLinkDuplex
    from .ha_configurations_interface_ha2backup_link_speed import HaConfigurationsInterfaceHa2BackupLinkSpeed
    from .ha_configurations_interface_ha2link_duplex import HaConfigurationsInterfaceHa2LinkDuplex
    from .ha_configurations_interface_ha2link_speed import HaConfigurationsInterfaceHa2LinkSpeed
    from .ha_configurations_interface_ha3 import HaConfigurationsInterfaceHa3
    from .ha_devices import HaDevices
    from .ha_devices_device import HaDevicesDevice
    from .ha_devices_folder import HaDevicesFolder
    from .ha_devices_ha_devices_item import HaDevicesHaDevicesItem
    from .ha_devices_snippet import HaDevicesSnippet
    from .management_interface import ManagementInterface
    from .management_interface_device import ManagementInterfaceDevice
    from .management_interface_folder import ManagementInterfaceFolder
    from .management_interface_management_interface import ManagementInterfaceManagementInterface
    from .management_interface_management_interface_mgmt_type import ManagementInterfaceManagementInterfaceMgmtType
    from .management_interface_management_interface_mgmt_type_dhcp_client import (
        ManagementInterfaceManagementInterfaceMgmtTypeDhcpClient,
    )
    from .management_interface_management_interface_mgmt_type_dhcp_client_dhcp_client import (
        ManagementInterfaceManagementInterfaceMgmtTypeDhcpClientDhcpClient,
    )
    from .management_interface_management_interface_mgmt_type_static import (
        ManagementInterfaceManagementInterfaceMgmtTypeStatic,
    )
    from .management_interface_management_interface_permitted_ip_item import (
        ManagementInterfaceManagementInterfacePermittedIpItem,
    )
    from .management_interface_management_interface_service import ManagementInterfaceManagementInterfaceService
    from .management_interface_management_interface_speed_duplex import (
        ManagementInterfaceManagementInterfaceSpeedDuplex,
    )
    from .management_interface_snippet import ManagementInterfaceSnippet
    from .motd_banner_settings import MotdBannerSettings
    from .motd_banner_settings_device import MotdBannerSettingsDevice
    from .motd_banner_settings_folder import MotdBannerSettingsFolder
    from .motd_banner_settings_motd_and_banner import MotdBannerSettingsMotdAndBanner
    from .motd_banner_settings_motd_and_banner_severity import MotdBannerSettingsMotdAndBannerSeverity
    from .motd_banner_settings_snippet import MotdBannerSettingsSnippet
    from .motd_color import MotdColor
    from .service_route import ServiceRoute
    from .service_route_device import ServiceRouteDevice
    from .service_route_folder import ServiceRouteFolder
    from .service_route_route import ServiceRouteRoute
    from .service_route_route_destination_item import ServiceRouteRouteDestinationItem
    from .service_route_route_destination_item_source import ServiceRouteRouteDestinationItemSource
    from .service_route_route_service_item import ServiceRouteRouteServiceItem
    from .service_route_route_service_item_name import ServiceRouteRouteServiceItemName
    from .service_route_route_service_item_source import ServiceRouteRouteServiceItemSource
    from .service_route_route_service_item_source_source import ServiceRouteRouteServiceItemSourceSource
    from .service_route_route_service_item_source_v6 import ServiceRouteRouteServiceItemSourceV6
    from .service_route_route_service_item_source_v6source_v6 import ServiceRouteRouteServiceItemSourceV6SourceV6
    from .service_route_snippet import ServiceRouteSnippet
    from .service_settings import ServiceSettings
    from .service_settings_device import ServiceSettingsDevice
    from .service_settings_folder import ServiceSettingsFolder
    from .service_settings_services import ServiceSettingsServices
    from .service_settings_services_dns_setting import ServiceSettingsServicesDnsSetting
    from .service_settings_services_dns_setting_dns_proxy_object import ServiceSettingsServicesDnsSettingDnsProxyObject
    from .service_settings_services_dns_setting_servers import ServiceSettingsServicesDnsSettingServers
    from .service_settings_services_dns_setting_servers_servers import ServiceSettingsServicesDnsSettingServersServers
    from .service_settings_services_ntp_servers import ServiceSettingsServicesNtpServers
    from .service_settings_services_ntp_servers_primary_ntp_server import (
        ServiceSettingsServicesNtpServersPrimaryNtpServer,
    )
    from .service_settings_services_ntp_servers_primary_ntp_server_authentication_type import (
        ServiceSettingsServicesNtpServersPrimaryNtpServerAuthenticationType,
    )
    from .service_settings_services_ntp_servers_primary_ntp_server_authentication_type_autokey import (
        ServiceSettingsServicesNtpServersPrimaryNtpServerAuthenticationTypeAutokey,
    )
    from .service_settings_services_ntp_servers_primary_ntp_server_authentication_type_none import (
        ServiceSettingsServicesNtpServersPrimaryNtpServerAuthenticationTypeNone,
    )
    from .service_settings_services_ntp_servers_primary_ntp_server_authentication_type_symmetric_key import (
        ServiceSettingsServicesNtpServersPrimaryNtpServerAuthenticationTypeSymmetricKey,
    )
    from .service_settings_services_ntp_servers_primary_ntp_server_authentication_type_symmetric_key_symmetric_key import (
        ServiceSettingsServicesNtpServersPrimaryNtpServerAuthenticationTypeSymmetricKeySymmetricKey,
    )
    from .service_settings_services_ntp_servers_primary_ntp_server_authentication_type_symmetric_key_symmetric_key_algorithm import (
        ServiceSettingsServicesNtpServersPrimaryNtpServerAuthenticationTypeSymmetricKeySymmetricKeyAlgorithm,
    )
    from .service_settings_services_ntp_servers_primary_ntp_server_authentication_type_symmetric_key_symmetric_key_algorithm_md5 import (
        ServiceSettingsServicesNtpServersPrimaryNtpServerAuthenticationTypeSymmetricKeySymmetricKeyAlgorithmMd5,
    )
    from .service_settings_services_ntp_servers_primary_ntp_server_authentication_type_symmetric_key_symmetric_key_algorithm_sha1 import (
        ServiceSettingsServicesNtpServersPrimaryNtpServerAuthenticationTypeSymmetricKeySymmetricKeyAlgorithmSha1,
    )
    from .service_settings_services_ntp_servers_secondary_ntp_server import (
        ServiceSettingsServicesNtpServersSecondaryNtpServer,
    )
    from .service_settings_services_ntp_servers_secondary_ntp_server_authentication_type import (
        ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationType,
    )
    from .service_settings_services_ntp_servers_secondary_ntp_server_authentication_type_autokey import (
        ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeAutokey,
    )
    from .service_settings_services_ntp_servers_secondary_ntp_server_authentication_type_none import (
        ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeNone,
    )
    from .service_settings_services_ntp_servers_secondary_ntp_server_authentication_type_symmetric_key import (
        ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeSymmetricKey,
    )
    from .service_settings_services_ntp_servers_secondary_ntp_server_authentication_type_symmetric_key_symmetric_key import (
        ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeSymmetricKeySymmetricKey,
    )
    from .service_settings_services_ntp_servers_secondary_ntp_server_authentication_type_symmetric_key_symmetric_key_algorithm import (
        ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeSymmetricKeySymmetricKeyAlgorithm,
    )
    from .service_settings_services_ntp_servers_secondary_ntp_server_authentication_type_symmetric_key_symmetric_key_algorithm_md5 import (
        ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeSymmetricKeySymmetricKeyAlgorithmMd5,
    )
    from .service_settings_services_ntp_servers_secondary_ntp_server_authentication_type_symmetric_key_symmetric_key_algorithm_sha1 import (
        ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeSymmetricKeySymmetricKeyAlgorithmSha1,
    )
    from .service_settings_snippet import ServiceSettingsSnippet
    from .session_settings import SessionSettings
    from .session_settings_device import SessionSettingsDevice
    from .session_settings_folder import SessionSettingsFolder
    from .session_settings_session_settings import SessionSettingsSessionSettings
    from .session_settings_session_settings_config import SessionSettingsSessionSettingsConfig
    from .session_settings_session_settings_icmpv6rate_limit import SessionSettingsSessionSettingsIcmpv6RateLimit
    from .session_settings_session_settings_jumbo_frame import SessionSettingsSessionSettingsJumboFrame
    from .session_settings_session_settings_nat import SessionSettingsSessionSettingsNat
    from .session_settings_session_settings_nat64 import SessionSettingsSessionSettingsNat64
    from .session_settings_session_settings_nat_dipp_oversub import SessionSettingsSessionSettingsNatDippOversub
    from .session_settings_snippet import SessionSettingsSnippet
    from .session_timeouts import SessionTimeouts
    from .session_timeouts_device import SessionTimeoutsDevice
    from .session_timeouts_folder import SessionTimeoutsFolder
    from .session_timeouts_session_timeouts import SessionTimeoutsSessionTimeouts
    from .session_timeouts_snippet import SessionTimeoutsSnippet
    from .tcp_settings import TcpSettings
    from .tcp_settings_device import TcpSettingsDevice
    from .tcp_settings_folder import TcpSettingsFolder
    from .tcp_settings_snippet import TcpSettingsSnippet
    from .tcp_settings_tcp import TcpSettingsTcp
    from .tcp_settings_tcp_asymmetric_path import TcpSettingsTcpAsymmetricPath
    from .tcp_settings_tcp_siptcp_cleartext_proxy import TcpSettingsTcpSiptcpCleartextProxy
    from .tcp_settings_tcp_urgent_data import TcpSettingsTcpUrgentData
    from .update_schedule import UpdateSchedule
    from .update_schedule_device import UpdateScheduleDevice
    from .update_schedule_folder import UpdateScheduleFolder
    from .update_schedule_snippet import UpdateScheduleSnippet
    from .update_schedule_update_schedule import UpdateScheduleUpdateSchedule
    from .update_schedule_update_schedule_anti_virus import UpdateScheduleUpdateScheduleAntiVirus
    from .update_schedule_update_schedule_anti_virus_recurring import UpdateScheduleUpdateScheduleAntiVirusRecurring
    from .update_schedule_update_schedule_anti_virus_recurring_daily import (
        UpdateScheduleUpdateScheduleAntiVirusRecurringDaily,
    )
    from .update_schedule_update_schedule_anti_virus_recurring_daily_daily import (
        UpdateScheduleUpdateScheduleAntiVirusRecurringDailyDaily,
    )
    from .update_schedule_update_schedule_anti_virus_recurring_daily_daily_action import (
        UpdateScheduleUpdateScheduleAntiVirusRecurringDailyDailyAction,
    )
    from .update_schedule_update_schedule_anti_virus_recurring_hourly import (
        UpdateScheduleUpdateScheduleAntiVirusRecurringHourly,
    )
    from .update_schedule_update_schedule_anti_virus_recurring_hourly_hourly import (
        UpdateScheduleUpdateScheduleAntiVirusRecurringHourlyHourly,
    )
    from .update_schedule_update_schedule_anti_virus_recurring_hourly_hourly_action import (
        UpdateScheduleUpdateScheduleAntiVirusRecurringHourlyHourlyAction,
    )
    from .update_schedule_update_schedule_anti_virus_recurring_none import (
        UpdateScheduleUpdateScheduleAntiVirusRecurringNone,
    )
    from .update_schedule_update_schedule_anti_virus_recurring_weekly import (
        UpdateScheduleUpdateScheduleAntiVirusRecurringWeekly,
    )
    from .update_schedule_update_schedule_anti_virus_recurring_weekly_weekly import (
        UpdateScheduleUpdateScheduleAntiVirusRecurringWeeklyWeekly,
    )
    from .update_schedule_update_schedule_anti_virus_recurring_weekly_weekly_action import (
        UpdateScheduleUpdateScheduleAntiVirusRecurringWeeklyWeeklyAction,
    )
    from .update_schedule_update_schedule_anti_virus_recurring_weekly_weekly_day_of_week import (
        UpdateScheduleUpdateScheduleAntiVirusRecurringWeeklyWeeklyDayOfWeek,
    )
    from .update_schedule_update_schedule_threats import UpdateScheduleUpdateScheduleThreats
    from .update_schedule_update_schedule_threats_recurring import UpdateScheduleUpdateScheduleThreatsRecurring
    from .update_schedule_update_schedule_threats_recurring_daily import (
        UpdateScheduleUpdateScheduleThreatsRecurringDaily,
    )
    from .update_schedule_update_schedule_threats_recurring_daily_daily import (
        UpdateScheduleUpdateScheduleThreatsRecurringDailyDaily,
    )
    from .update_schedule_update_schedule_threats_recurring_daily_daily_action import (
        UpdateScheduleUpdateScheduleThreatsRecurringDailyDailyAction,
    )
    from .update_schedule_update_schedule_threats_recurring_every30mins import (
        UpdateScheduleUpdateScheduleThreatsRecurringEvery30Mins,
    )
    from .update_schedule_update_schedule_threats_recurring_every30mins_every30mins import (
        UpdateScheduleUpdateScheduleThreatsRecurringEvery30MinsEvery30Mins,
    )
    from .update_schedule_update_schedule_threats_recurring_every30mins_every30mins_action import (
        UpdateScheduleUpdateScheduleThreatsRecurringEvery30MinsEvery30MinsAction,
    )
    from .update_schedule_update_schedule_threats_recurring_hourly import (
        UpdateScheduleUpdateScheduleThreatsRecurringHourly,
    )
    from .update_schedule_update_schedule_threats_recurring_hourly_hourly import (
        UpdateScheduleUpdateScheduleThreatsRecurringHourlyHourly,
    )
    from .update_schedule_update_schedule_threats_recurring_hourly_hourly_action import (
        UpdateScheduleUpdateScheduleThreatsRecurringHourlyHourlyAction,
    )
    from .update_schedule_update_schedule_threats_recurring_none import UpdateScheduleUpdateScheduleThreatsRecurringNone
    from .update_schedule_update_schedule_threats_recurring_weekly import (
        UpdateScheduleUpdateScheduleThreatsRecurringWeekly,
    )
    from .update_schedule_update_schedule_threats_recurring_weekly_weekly import (
        UpdateScheduleUpdateScheduleThreatsRecurringWeeklyWeekly,
    )
    from .update_schedule_update_schedule_threats_recurring_weekly_weekly_action import (
        UpdateScheduleUpdateScheduleThreatsRecurringWeeklyWeeklyAction,
    )
    from .update_schedule_update_schedule_threats_recurring_weekly_weekly_day_of_week import (
        UpdateScheduleUpdateScheduleThreatsRecurringWeeklyWeeklyDayOfWeek,
    )
    from .update_schedule_update_schedule_wildfire import UpdateScheduleUpdateScheduleWildfire
    from .update_schedule_update_schedule_wildfire_recurring import UpdateScheduleUpdateScheduleWildfireRecurring
    from .update_schedule_update_schedule_wildfire_recurring_every15mins import (
        UpdateScheduleUpdateScheduleWildfireRecurringEvery15Mins,
    )
    from .update_schedule_update_schedule_wildfire_recurring_every15mins_every15mins import (
        UpdateScheduleUpdateScheduleWildfireRecurringEvery15MinsEvery15Mins,
    )
    from .update_schedule_update_schedule_wildfire_recurring_every15mins_every15mins_action import (
        UpdateScheduleUpdateScheduleWildfireRecurringEvery15MinsEvery15MinsAction,
    )
    from .update_schedule_update_schedule_wildfire_recurring_every30mins import (
        UpdateScheduleUpdateScheduleWildfireRecurringEvery30Mins,
    )
    from .update_schedule_update_schedule_wildfire_recurring_every30mins_every30mins import (
        UpdateScheduleUpdateScheduleWildfireRecurringEvery30MinsEvery30Mins,
    )
    from .update_schedule_update_schedule_wildfire_recurring_every30mins_every30mins_action import (
        UpdateScheduleUpdateScheduleWildfireRecurringEvery30MinsEvery30MinsAction,
    )
    from .update_schedule_update_schedule_wildfire_recurring_every_hour import (
        UpdateScheduleUpdateScheduleWildfireRecurringEveryHour,
    )
    from .update_schedule_update_schedule_wildfire_recurring_every_hour_every_hour import (
        UpdateScheduleUpdateScheduleWildfireRecurringEveryHourEveryHour,
    )
    from .update_schedule_update_schedule_wildfire_recurring_every_hour_every_hour_action import (
        UpdateScheduleUpdateScheduleWildfireRecurringEveryHourEveryHourAction,
    )
    from .update_schedule_update_schedule_wildfire_recurring_every_min import (
        UpdateScheduleUpdateScheduleWildfireRecurringEveryMin,
    )
    from .update_schedule_update_schedule_wildfire_recurring_every_min_every_min import (
        UpdateScheduleUpdateScheduleWildfireRecurringEveryMinEveryMin,
    )
    from .update_schedule_update_schedule_wildfire_recurring_every_min_every_min_action import (
        UpdateScheduleUpdateScheduleWildfireRecurringEveryMinEveryMinAction,
    )
    from .update_schedule_update_schedule_wildfire_recurring_none import (
        UpdateScheduleUpdateScheduleWildfireRecurringNone,
    )
    from .update_schedule_update_schedule_wildfire_recurring_real_time import (
        UpdateScheduleUpdateScheduleWildfireRecurringRealTime,
    )
    from .vpn_settings import VpnSettings
    from .vpn_settings_device import VpnSettingsDevice
    from .vpn_settings_folder import VpnSettingsFolder
    from .vpn_settings_snippet import VpnSettingsSnippet
    from .vpn_settings_vpn import VpnSettingsVpn
    from .vpn_settings_vpn_ikev2 import VpnSettingsVpnIkev2
_dynamic_imports: typing.Dict[str, str] = {
    "AuthenticationSettings": ".authentication_settings",
    "AuthenticationSettingsAuthentication": ".authentication_settings_authentication",
    "AuthenticationSettingsDevice": ".authentication_settings_device",
    "AuthenticationSettingsFolder": ".authentication_settings_folder",
    "AuthenticationSettingsSnippet": ".authentication_settings_snippet",
    "Autoscale": ".autoscale",
    "AutoscaleDevice": ".autoscale_device",
    "AutoscaleFolder": ".autoscale_folder",
    "AutoscaleSnippet": ".autoscale_snippet",
    "AwsCloudwatch": ".aws_cloudwatch",
    "AzureAdvancedMetrics": ".azure_advanced_metrics",
    "ContentCloudSettings": ".content_cloud_settings",
    "ContentCloudSettingsDevice": ".content_cloud_settings_device",
    "ContentCloudSettingsFolder": ".content_cloud_settings_folder",
    "ContentCloudSettingsHawkeye": ".content_cloud_settings_hawkeye",
    "ContentCloudSettingsHawkeyeConnPoolSettings": ".content_cloud_settings_hawkeye_conn_pool_settings",
    "ContentCloudSettingsHawkeyePaeDiscovery": ".content_cloud_settings_hawkeye_pae_discovery",
    "ContentCloudSettingsSnippet": ".content_cloud_settings_snippet",
    "ContentIdSettings": ".content_id_settings",
    "ContentIdSettingsContentId": ".content_id_settings_content_id",
    "ContentIdSettingsContentIdApplication": ".content_id_settings_content_id_application",
    "ContentIdSettingsDevice": ".content_id_settings_device",
    "ContentIdSettingsFolder": ".content_id_settings_folder",
    "ContentIdSettingsSnippet": ".content_id_settings_snippet",
    "DeviceContextSegmentAssociation": ".device_context_segment_association",
    "DeviceContextSegmentAssociationDevice": ".device_context_segment_association_device",
    "DeviceContextSegmentAssociationFolder": ".device_context_segment_association_folder",
    "DeviceContextSegmentAssociationSnippet": ".device_context_segment_association_snippet",
    "DeviceRedistributionCollector": ".device_redistribution_collector",
    "DeviceRedistributionCollectorDevice": ".device_redistribution_collector_device",
    "DeviceRedistributionCollectorFolder": ".device_redistribution_collector_folder",
    "DeviceRedistributionCollectorRedistributionCollector": ".device_redistribution_collector_redistribution_collector",
    "DeviceRedistributionCollectorSnippet": ".device_redistribution_collector_snippet",
    "ErrorDetailCauseInfo": ".error_detail_cause_info",
    "ErrorDetailCauseInfos": ".error_detail_cause_infos",
    "GcpCloudwatch": ".gcp_cloudwatch",
    "GeneralSettings": ".general_settings",
    "GeneralSettingsDevice": ".general_settings_device",
    "GeneralSettingsFolder": ".general_settings_folder",
    "GeneralSettingsGeneral": ".general_settings_general",
    "GeneralSettingsGeneralGeoLocation": ".general_settings_general_geo_location",
    "GeneralSettingsGeneralLocale": ".general_settings_general_locale",
    "GeneralSettingsGeneralSetting": ".general_settings_general_setting",
    "GeneralSettingsGeneralSettingManagement": ".general_settings_general_setting_management",
    "GeneralSettingsSnippet": ".general_settings_snippet",
    "GenericError": ".generic_error",
    "HaConfigurations": ".ha_configurations",
    "HaConfigurationsAutocomplete": ".ha_configurations_autocomplete",
    "HaConfigurationsAutocompleteDataItem": ".ha_configurations_autocomplete_data_item",
    "HaConfigurationsGroup": ".ha_configurations_group",
    "HaConfigurationsGroupConfigurationSynchronization": ".ha_configurations_group_configuration_synchronization",
    "HaConfigurationsGroupElectionOption": ".ha_configurations_group_election_option",
    "HaConfigurationsGroupElectionOptionHaRole": ".ha_configurations_group_election_option_ha_role",
    "HaConfigurationsGroupElectionOptionTimers": ".ha_configurations_group_election_option_timers",
    "HaConfigurationsGroupElectionOptionTimersAdvanced": ".ha_configurations_group_election_option_timers_advanced",
    "HaConfigurationsGroupHa": ".ha_configurations_group_ha",
    "HaConfigurationsGroupMode": ".ha_configurations_group_mode",
    "HaConfigurationsGroupModeActiveActive": ".ha_configurations_group_mode_active_active",
    "HaConfigurationsGroupModeActiveActiveDeviceId": ".ha_configurations_group_mode_active_active_device_id",
    "HaConfigurationsGroupModeActiveActiveNetworkConfiguration": ".ha_configurations_group_mode_active_active_network_configuration",
    "HaConfigurationsGroupModeActiveActiveNetworkConfigurationSync": ".ha_configurations_group_mode_active_active_network_configuration_sync",
    "HaConfigurationsGroupModeActiveActiveNetworkConfigurationSyncLogicalRouter": ".ha_configurations_group_mode_active_active_network_configuration_sync_logical_router",
    "HaConfigurationsGroupModeActiveActiveNetworkConfigurationSyncQos": ".ha_configurations_group_mode_active_active_network_configuration_sync_qos",
    "HaConfigurationsGroupModeActiveActiveSessionOwnerSelection": ".ha_configurations_group_mode_active_active_session_owner_selection",
    "HaConfigurationsGroupModeActiveActiveVirtualAddressItem": ".ha_configurations_group_mode_active_active_virtual_address_item",
    "HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpItem": ".ha_configurations_group_mode_active_active_virtual_address_item_ip_item",
    "HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpItemFloating": ".ha_configurations_group_mode_active_active_virtual_address_item_ip_item_floating",
    "HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpItemFloatingDevicePriority": ".ha_configurations_group_mode_active_active_virtual_address_item_ip_item_floating_device_priority",
    "HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpv6Item": ".ha_configurations_group_mode_active_active_virtual_address_item_ipv6item",
    "HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpv6ItemFloating": ".ha_configurations_group_mode_active_active_virtual_address_item_ipv6item_floating",
    "HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpv6ItemFloatingDevicePriority": ".ha_configurations_group_mode_active_active_virtual_address_item_ipv6item_floating_device_priority",
    "HaConfigurationsGroupModeActivePassive": ".ha_configurations_group_mode_active_passive",
    "HaConfigurationsGroupModeActivePassivePassiveLinkState": ".ha_configurations_group_mode_active_passive_passive_link_state",
    "HaConfigurationsGroupMonitoring": ".ha_configurations_group_monitoring",
    "HaConfigurationsGroupMonitoringLinkMonitoring": ".ha_configurations_group_monitoring_link_monitoring",
    "HaConfigurationsGroupMonitoringLinkMonitoringFailureCondition": ".ha_configurations_group_monitoring_link_monitoring_failure_condition",
    "HaConfigurationsGroupMonitoringLinkMonitoringLinkGroupItem": ".ha_configurations_group_monitoring_link_monitoring_link_group_item",
    "HaConfigurationsGroupMonitoringLinkMonitoringLinkGroupItemFailureCondition": ".ha_configurations_group_monitoring_link_monitoring_link_group_item_failure_condition",
    "HaConfigurationsGroupMonitoringPathMonitoring": ".ha_configurations_group_monitoring_path_monitoring",
    "HaConfigurationsGroupMonitoringPathMonitoringFailureCondition": ".ha_configurations_group_monitoring_path_monitoring_failure_condition",
    "HaConfigurationsGroupMonitoringPathMonitoringPathGroup": ".ha_configurations_group_monitoring_path_monitoring_path_group",
    "HaConfigurationsGroupMonitoringPathMonitoringPathGroupLogicalRouterItem": ".ha_configurations_group_monitoring_path_monitoring_path_group_logical_router_item",
    "HaConfigurationsGroupMonitoringPathMonitoringPathGroupLogicalRouterItemDestinationIpGroupItem": ".ha_configurations_group_monitoring_path_monitoring_path_group_logical_router_item_destination_ip_group_item",
    "HaConfigurationsGroupMonitoringPathMonitoringPathGroupLogicalRouterItemDestinationIpGroupItemFailureCondition": ".ha_configurations_group_monitoring_path_monitoring_path_group_logical_router_item_destination_ip_group_item_failure_condition",
    "HaConfigurationsGroupMonitoringPathMonitoringPathGroupLogicalRouterItemFailureCondition": ".ha_configurations_group_monitoring_path_monitoring_path_group_logical_router_item_failure_condition",
    "HaConfigurationsGroupMonitoringPathMonitoringPathGroupVlanItem": ".ha_configurations_group_monitoring_path_monitoring_path_group_vlan_item",
    "HaConfigurationsGroupMonitoringPathMonitoringPathGroupVlanItemDestinationIpGroupItem": ".ha_configurations_group_monitoring_path_monitoring_path_group_vlan_item_destination_ip_group_item",
    "HaConfigurationsGroupMonitoringPathMonitoringPathGroupVlanItemDestinationIpGroupItemFailureCondition": ".ha_configurations_group_monitoring_path_monitoring_path_group_vlan_item_destination_ip_group_item_failure_condition",
    "HaConfigurationsGroupMonitoringPathMonitoringPathGroupVlanItemFailureCondition": ".ha_configurations_group_monitoring_path_monitoring_path_group_vlan_item_failure_condition",
    "HaConfigurationsGroupStateSynchronization": ".ha_configurations_group_state_synchronization",
    "HaConfigurationsGroupStateSynchronizationHa2KeepAlive": ".ha_configurations_group_state_synchronization_ha2keep_alive",
    "HaConfigurationsGroupStateSynchronizationHa2KeepAliveAction": ".ha_configurations_group_state_synchronization_ha2keep_alive_action",
    "HaConfigurationsGroupStateSynchronizationTransport": ".ha_configurations_group_state_synchronization_transport",
    "HaConfigurationsInterface": ".ha_configurations_interface",
    "HaConfigurationsInterfaceHa1": ".ha_configurations_interface_ha1",
    "HaConfigurationsInterfaceHa1Backup": ".ha_configurations_interface_ha1backup",
    "HaConfigurationsInterfaceHa1BackupLinkDuplex": ".ha_configurations_interface_ha1backup_link_duplex",
    "HaConfigurationsInterfaceHa1BackupLinkSpeed": ".ha_configurations_interface_ha1backup_link_speed",
    "HaConfigurationsInterfaceHa1Encryption": ".ha_configurations_interface_ha1encryption",
    "HaConfigurationsInterfaceHa1LinkDuplex": ".ha_configurations_interface_ha1link_duplex",
    "HaConfigurationsInterfaceHa1LinkSpeed": ".ha_configurations_interface_ha1link_speed",
    "HaConfigurationsInterfaceHa2": ".ha_configurations_interface_ha2",
    "HaConfigurationsInterfaceHa2Backup": ".ha_configurations_interface_ha2backup",
    "HaConfigurationsInterfaceHa2BackupLinkDuplex": ".ha_configurations_interface_ha2backup_link_duplex",
    "HaConfigurationsInterfaceHa2BackupLinkSpeed": ".ha_configurations_interface_ha2backup_link_speed",
    "HaConfigurationsInterfaceHa2LinkDuplex": ".ha_configurations_interface_ha2link_duplex",
    "HaConfigurationsInterfaceHa2LinkSpeed": ".ha_configurations_interface_ha2link_speed",
    "HaConfigurationsInterfaceHa3": ".ha_configurations_interface_ha3",
    "HaDevices": ".ha_devices",
    "HaDevicesDevice": ".ha_devices_device",
    "HaDevicesFolder": ".ha_devices_folder",
    "HaDevicesHaDevicesItem": ".ha_devices_ha_devices_item",
    "HaDevicesSnippet": ".ha_devices_snippet",
    "ManagementInterface": ".management_interface",
    "ManagementInterfaceDevice": ".management_interface_device",
    "ManagementInterfaceFolder": ".management_interface_folder",
    "ManagementInterfaceManagementInterface": ".management_interface_management_interface",
    "ManagementInterfaceManagementInterfaceMgmtType": ".management_interface_management_interface_mgmt_type",
    "ManagementInterfaceManagementInterfaceMgmtTypeDhcpClient": ".management_interface_management_interface_mgmt_type_dhcp_client",
    "ManagementInterfaceManagementInterfaceMgmtTypeDhcpClientDhcpClient": ".management_interface_management_interface_mgmt_type_dhcp_client_dhcp_client",
    "ManagementInterfaceManagementInterfaceMgmtTypeStatic": ".management_interface_management_interface_mgmt_type_static",
    "ManagementInterfaceManagementInterfacePermittedIpItem": ".management_interface_management_interface_permitted_ip_item",
    "ManagementInterfaceManagementInterfaceService": ".management_interface_management_interface_service",
    "ManagementInterfaceManagementInterfaceSpeedDuplex": ".management_interface_management_interface_speed_duplex",
    "ManagementInterfaceSnippet": ".management_interface_snippet",
    "MotdBannerSettings": ".motd_banner_settings",
    "MotdBannerSettingsDevice": ".motd_banner_settings_device",
    "MotdBannerSettingsFolder": ".motd_banner_settings_folder",
    "MotdBannerSettingsMotdAndBanner": ".motd_banner_settings_motd_and_banner",
    "MotdBannerSettingsMotdAndBannerSeverity": ".motd_banner_settings_motd_and_banner_severity",
    "MotdBannerSettingsSnippet": ".motd_banner_settings_snippet",
    "MotdColor": ".motd_color",
    "ServiceRoute": ".service_route",
    "ServiceRouteDevice": ".service_route_device",
    "ServiceRouteFolder": ".service_route_folder",
    "ServiceRouteRoute": ".service_route_route",
    "ServiceRouteRouteDestinationItem": ".service_route_route_destination_item",
    "ServiceRouteRouteDestinationItemSource": ".service_route_route_destination_item_source",
    "ServiceRouteRouteServiceItem": ".service_route_route_service_item",
    "ServiceRouteRouteServiceItemName": ".service_route_route_service_item_name",
    "ServiceRouteRouteServiceItemSource": ".service_route_route_service_item_source",
    "ServiceRouteRouteServiceItemSourceSource": ".service_route_route_service_item_source_source",
    "ServiceRouteRouteServiceItemSourceV6": ".service_route_route_service_item_source_v6",
    "ServiceRouteRouteServiceItemSourceV6SourceV6": ".service_route_route_service_item_source_v6source_v6",
    "ServiceRouteSnippet": ".service_route_snippet",
    "ServiceSettings": ".service_settings",
    "ServiceSettingsDevice": ".service_settings_device",
    "ServiceSettingsFolder": ".service_settings_folder",
    "ServiceSettingsServices": ".service_settings_services",
    "ServiceSettingsServicesDnsSetting": ".service_settings_services_dns_setting",
    "ServiceSettingsServicesDnsSettingDnsProxyObject": ".service_settings_services_dns_setting_dns_proxy_object",
    "ServiceSettingsServicesDnsSettingServers": ".service_settings_services_dns_setting_servers",
    "ServiceSettingsServicesDnsSettingServersServers": ".service_settings_services_dns_setting_servers_servers",
    "ServiceSettingsServicesNtpServers": ".service_settings_services_ntp_servers",
    "ServiceSettingsServicesNtpServersPrimaryNtpServer": ".service_settings_services_ntp_servers_primary_ntp_server",
    "ServiceSettingsServicesNtpServersPrimaryNtpServerAuthenticationType": ".service_settings_services_ntp_servers_primary_ntp_server_authentication_type",
    "ServiceSettingsServicesNtpServersPrimaryNtpServerAuthenticationTypeAutokey": ".service_settings_services_ntp_servers_primary_ntp_server_authentication_type_autokey",
    "ServiceSettingsServicesNtpServersPrimaryNtpServerAuthenticationTypeNone": ".service_settings_services_ntp_servers_primary_ntp_server_authentication_type_none",
    "ServiceSettingsServicesNtpServersPrimaryNtpServerAuthenticationTypeSymmetricKey": ".service_settings_services_ntp_servers_primary_ntp_server_authentication_type_symmetric_key",
    "ServiceSettingsServicesNtpServersPrimaryNtpServerAuthenticationTypeSymmetricKeySymmetricKey": ".service_settings_services_ntp_servers_primary_ntp_server_authentication_type_symmetric_key_symmetric_key",
    "ServiceSettingsServicesNtpServersPrimaryNtpServerAuthenticationTypeSymmetricKeySymmetricKeyAlgorithm": ".service_settings_services_ntp_servers_primary_ntp_server_authentication_type_symmetric_key_symmetric_key_algorithm",
    "ServiceSettingsServicesNtpServersPrimaryNtpServerAuthenticationTypeSymmetricKeySymmetricKeyAlgorithmMd5": ".service_settings_services_ntp_servers_primary_ntp_server_authentication_type_symmetric_key_symmetric_key_algorithm_md5",
    "ServiceSettingsServicesNtpServersPrimaryNtpServerAuthenticationTypeSymmetricKeySymmetricKeyAlgorithmSha1": ".service_settings_services_ntp_servers_primary_ntp_server_authentication_type_symmetric_key_symmetric_key_algorithm_sha1",
    "ServiceSettingsServicesNtpServersSecondaryNtpServer": ".service_settings_services_ntp_servers_secondary_ntp_server",
    "ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationType": ".service_settings_services_ntp_servers_secondary_ntp_server_authentication_type",
    "ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeAutokey": ".service_settings_services_ntp_servers_secondary_ntp_server_authentication_type_autokey",
    "ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeNone": ".service_settings_services_ntp_servers_secondary_ntp_server_authentication_type_none",
    "ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeSymmetricKey": ".service_settings_services_ntp_servers_secondary_ntp_server_authentication_type_symmetric_key",
    "ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeSymmetricKeySymmetricKey": ".service_settings_services_ntp_servers_secondary_ntp_server_authentication_type_symmetric_key_symmetric_key",
    "ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeSymmetricKeySymmetricKeyAlgorithm": ".service_settings_services_ntp_servers_secondary_ntp_server_authentication_type_symmetric_key_symmetric_key_algorithm",
    "ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeSymmetricKeySymmetricKeyAlgorithmMd5": ".service_settings_services_ntp_servers_secondary_ntp_server_authentication_type_symmetric_key_symmetric_key_algorithm_md5",
    "ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeSymmetricKeySymmetricKeyAlgorithmSha1": ".service_settings_services_ntp_servers_secondary_ntp_server_authentication_type_symmetric_key_symmetric_key_algorithm_sha1",
    "ServiceSettingsSnippet": ".service_settings_snippet",
    "SessionSettings": ".session_settings",
    "SessionSettingsDevice": ".session_settings_device",
    "SessionSettingsFolder": ".session_settings_folder",
    "SessionSettingsSessionSettings": ".session_settings_session_settings",
    "SessionSettingsSessionSettingsConfig": ".session_settings_session_settings_config",
    "SessionSettingsSessionSettingsIcmpv6RateLimit": ".session_settings_session_settings_icmpv6rate_limit",
    "SessionSettingsSessionSettingsJumboFrame": ".session_settings_session_settings_jumbo_frame",
    "SessionSettingsSessionSettingsNat": ".session_settings_session_settings_nat",
    "SessionSettingsSessionSettingsNat64": ".session_settings_session_settings_nat64",
    "SessionSettingsSessionSettingsNatDippOversub": ".session_settings_session_settings_nat_dipp_oversub",
    "SessionSettingsSnippet": ".session_settings_snippet",
    "SessionTimeouts": ".session_timeouts",
    "SessionTimeoutsDevice": ".session_timeouts_device",
    "SessionTimeoutsFolder": ".session_timeouts_folder",
    "SessionTimeoutsSessionTimeouts": ".session_timeouts_session_timeouts",
    "SessionTimeoutsSnippet": ".session_timeouts_snippet",
    "TcpSettings": ".tcp_settings",
    "TcpSettingsDevice": ".tcp_settings_device",
    "TcpSettingsFolder": ".tcp_settings_folder",
    "TcpSettingsSnippet": ".tcp_settings_snippet",
    "TcpSettingsTcp": ".tcp_settings_tcp",
    "TcpSettingsTcpAsymmetricPath": ".tcp_settings_tcp_asymmetric_path",
    "TcpSettingsTcpSiptcpCleartextProxy": ".tcp_settings_tcp_siptcp_cleartext_proxy",
    "TcpSettingsTcpUrgentData": ".tcp_settings_tcp_urgent_data",
    "UpdateSchedule": ".update_schedule",
    "UpdateScheduleDevice": ".update_schedule_device",
    "UpdateScheduleFolder": ".update_schedule_folder",
    "UpdateScheduleSnippet": ".update_schedule_snippet",
    "UpdateScheduleUpdateSchedule": ".update_schedule_update_schedule",
    "UpdateScheduleUpdateScheduleAntiVirus": ".update_schedule_update_schedule_anti_virus",
    "UpdateScheduleUpdateScheduleAntiVirusRecurring": ".update_schedule_update_schedule_anti_virus_recurring",
    "UpdateScheduleUpdateScheduleAntiVirusRecurringDaily": ".update_schedule_update_schedule_anti_virus_recurring_daily",
    "UpdateScheduleUpdateScheduleAntiVirusRecurringDailyDaily": ".update_schedule_update_schedule_anti_virus_recurring_daily_daily",
    "UpdateScheduleUpdateScheduleAntiVirusRecurringDailyDailyAction": ".update_schedule_update_schedule_anti_virus_recurring_daily_daily_action",
    "UpdateScheduleUpdateScheduleAntiVirusRecurringHourly": ".update_schedule_update_schedule_anti_virus_recurring_hourly",
    "UpdateScheduleUpdateScheduleAntiVirusRecurringHourlyHourly": ".update_schedule_update_schedule_anti_virus_recurring_hourly_hourly",
    "UpdateScheduleUpdateScheduleAntiVirusRecurringHourlyHourlyAction": ".update_schedule_update_schedule_anti_virus_recurring_hourly_hourly_action",
    "UpdateScheduleUpdateScheduleAntiVirusRecurringNone": ".update_schedule_update_schedule_anti_virus_recurring_none",
    "UpdateScheduleUpdateScheduleAntiVirusRecurringWeekly": ".update_schedule_update_schedule_anti_virus_recurring_weekly",
    "UpdateScheduleUpdateScheduleAntiVirusRecurringWeeklyWeekly": ".update_schedule_update_schedule_anti_virus_recurring_weekly_weekly",
    "UpdateScheduleUpdateScheduleAntiVirusRecurringWeeklyWeeklyAction": ".update_schedule_update_schedule_anti_virus_recurring_weekly_weekly_action",
    "UpdateScheduleUpdateScheduleAntiVirusRecurringWeeklyWeeklyDayOfWeek": ".update_schedule_update_schedule_anti_virus_recurring_weekly_weekly_day_of_week",
    "UpdateScheduleUpdateScheduleThreats": ".update_schedule_update_schedule_threats",
    "UpdateScheduleUpdateScheduleThreatsRecurring": ".update_schedule_update_schedule_threats_recurring",
    "UpdateScheduleUpdateScheduleThreatsRecurringDaily": ".update_schedule_update_schedule_threats_recurring_daily",
    "UpdateScheduleUpdateScheduleThreatsRecurringDailyDaily": ".update_schedule_update_schedule_threats_recurring_daily_daily",
    "UpdateScheduleUpdateScheduleThreatsRecurringDailyDailyAction": ".update_schedule_update_schedule_threats_recurring_daily_daily_action",
    "UpdateScheduleUpdateScheduleThreatsRecurringEvery30Mins": ".update_schedule_update_schedule_threats_recurring_every30mins",
    "UpdateScheduleUpdateScheduleThreatsRecurringEvery30MinsEvery30Mins": ".update_schedule_update_schedule_threats_recurring_every30mins_every30mins",
    "UpdateScheduleUpdateScheduleThreatsRecurringEvery30MinsEvery30MinsAction": ".update_schedule_update_schedule_threats_recurring_every30mins_every30mins_action",
    "UpdateScheduleUpdateScheduleThreatsRecurringHourly": ".update_schedule_update_schedule_threats_recurring_hourly",
    "UpdateScheduleUpdateScheduleThreatsRecurringHourlyHourly": ".update_schedule_update_schedule_threats_recurring_hourly_hourly",
    "UpdateScheduleUpdateScheduleThreatsRecurringHourlyHourlyAction": ".update_schedule_update_schedule_threats_recurring_hourly_hourly_action",
    "UpdateScheduleUpdateScheduleThreatsRecurringNone": ".update_schedule_update_schedule_threats_recurring_none",
    "UpdateScheduleUpdateScheduleThreatsRecurringWeekly": ".update_schedule_update_schedule_threats_recurring_weekly",
    "UpdateScheduleUpdateScheduleThreatsRecurringWeeklyWeekly": ".update_schedule_update_schedule_threats_recurring_weekly_weekly",
    "UpdateScheduleUpdateScheduleThreatsRecurringWeeklyWeeklyAction": ".update_schedule_update_schedule_threats_recurring_weekly_weekly_action",
    "UpdateScheduleUpdateScheduleThreatsRecurringWeeklyWeeklyDayOfWeek": ".update_schedule_update_schedule_threats_recurring_weekly_weekly_day_of_week",
    "UpdateScheduleUpdateScheduleWildfire": ".update_schedule_update_schedule_wildfire",
    "UpdateScheduleUpdateScheduleWildfireRecurring": ".update_schedule_update_schedule_wildfire_recurring",
    "UpdateScheduleUpdateScheduleWildfireRecurringEvery15Mins": ".update_schedule_update_schedule_wildfire_recurring_every15mins",
    "UpdateScheduleUpdateScheduleWildfireRecurringEvery15MinsEvery15Mins": ".update_schedule_update_schedule_wildfire_recurring_every15mins_every15mins",
    "UpdateScheduleUpdateScheduleWildfireRecurringEvery15MinsEvery15MinsAction": ".update_schedule_update_schedule_wildfire_recurring_every15mins_every15mins_action",
    "UpdateScheduleUpdateScheduleWildfireRecurringEvery30Mins": ".update_schedule_update_schedule_wildfire_recurring_every30mins",
    "UpdateScheduleUpdateScheduleWildfireRecurringEvery30MinsEvery30Mins": ".update_schedule_update_schedule_wildfire_recurring_every30mins_every30mins",
    "UpdateScheduleUpdateScheduleWildfireRecurringEvery30MinsEvery30MinsAction": ".update_schedule_update_schedule_wildfire_recurring_every30mins_every30mins_action",
    "UpdateScheduleUpdateScheduleWildfireRecurringEveryHour": ".update_schedule_update_schedule_wildfire_recurring_every_hour",
    "UpdateScheduleUpdateScheduleWildfireRecurringEveryHourEveryHour": ".update_schedule_update_schedule_wildfire_recurring_every_hour_every_hour",
    "UpdateScheduleUpdateScheduleWildfireRecurringEveryHourEveryHourAction": ".update_schedule_update_schedule_wildfire_recurring_every_hour_every_hour_action",
    "UpdateScheduleUpdateScheduleWildfireRecurringEveryMin": ".update_schedule_update_schedule_wildfire_recurring_every_min",
    "UpdateScheduleUpdateScheduleWildfireRecurringEveryMinEveryMin": ".update_schedule_update_schedule_wildfire_recurring_every_min_every_min",
    "UpdateScheduleUpdateScheduleWildfireRecurringEveryMinEveryMinAction": ".update_schedule_update_schedule_wildfire_recurring_every_min_every_min_action",
    "UpdateScheduleUpdateScheduleWildfireRecurringNone": ".update_schedule_update_schedule_wildfire_recurring_none",
    "UpdateScheduleUpdateScheduleWildfireRecurringRealTime": ".update_schedule_update_schedule_wildfire_recurring_real_time",
    "VpnSettings": ".vpn_settings",
    "VpnSettingsDevice": ".vpn_settings_device",
    "VpnSettingsFolder": ".vpn_settings_folder",
    "VpnSettingsSnippet": ".vpn_settings_snippet",
    "VpnSettingsVpn": ".vpn_settings_vpn",
    "VpnSettingsVpnIkev2": ".vpn_settings_vpn_ikev2",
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
    "AuthenticationSettings",
    "AuthenticationSettingsAuthentication",
    "AuthenticationSettingsDevice",
    "AuthenticationSettingsFolder",
    "AuthenticationSettingsSnippet",
    "Autoscale",
    "AutoscaleDevice",
    "AutoscaleFolder",
    "AutoscaleSnippet",
    "AwsCloudwatch",
    "AzureAdvancedMetrics",
    "ContentCloudSettings",
    "ContentCloudSettingsDevice",
    "ContentCloudSettingsFolder",
    "ContentCloudSettingsHawkeye",
    "ContentCloudSettingsHawkeyeConnPoolSettings",
    "ContentCloudSettingsHawkeyePaeDiscovery",
    "ContentCloudSettingsSnippet",
    "ContentIdSettings",
    "ContentIdSettingsContentId",
    "ContentIdSettingsContentIdApplication",
    "ContentIdSettingsDevice",
    "ContentIdSettingsFolder",
    "ContentIdSettingsSnippet",
    "DeviceContextSegmentAssociation",
    "DeviceContextSegmentAssociationDevice",
    "DeviceContextSegmentAssociationFolder",
    "DeviceContextSegmentAssociationSnippet",
    "DeviceRedistributionCollector",
    "DeviceRedistributionCollectorDevice",
    "DeviceRedistributionCollectorFolder",
    "DeviceRedistributionCollectorRedistributionCollector",
    "DeviceRedistributionCollectorSnippet",
    "ErrorDetailCauseInfo",
    "ErrorDetailCauseInfos",
    "GcpCloudwatch",
    "GeneralSettings",
    "GeneralSettingsDevice",
    "GeneralSettingsFolder",
    "GeneralSettingsGeneral",
    "GeneralSettingsGeneralGeoLocation",
    "GeneralSettingsGeneralLocale",
    "GeneralSettingsGeneralSetting",
    "GeneralSettingsGeneralSettingManagement",
    "GeneralSettingsSnippet",
    "GenericError",
    "HaConfigurations",
    "HaConfigurationsAutocomplete",
    "HaConfigurationsAutocompleteDataItem",
    "HaConfigurationsGroup",
    "HaConfigurationsGroupConfigurationSynchronization",
    "HaConfigurationsGroupElectionOption",
    "HaConfigurationsGroupElectionOptionHaRole",
    "HaConfigurationsGroupElectionOptionTimers",
    "HaConfigurationsGroupElectionOptionTimersAdvanced",
    "HaConfigurationsGroupHa",
    "HaConfigurationsGroupMode",
    "HaConfigurationsGroupModeActiveActive",
    "HaConfigurationsGroupModeActiveActiveDeviceId",
    "HaConfigurationsGroupModeActiveActiveNetworkConfiguration",
    "HaConfigurationsGroupModeActiveActiveNetworkConfigurationSync",
    "HaConfigurationsGroupModeActiveActiveNetworkConfigurationSyncLogicalRouter",
    "HaConfigurationsGroupModeActiveActiveNetworkConfigurationSyncQos",
    "HaConfigurationsGroupModeActiveActiveSessionOwnerSelection",
    "HaConfigurationsGroupModeActiveActiveVirtualAddressItem",
    "HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpItem",
    "HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpItemFloating",
    "HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpItemFloatingDevicePriority",
    "HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpv6Item",
    "HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpv6ItemFloating",
    "HaConfigurationsGroupModeActiveActiveVirtualAddressItemIpv6ItemFloatingDevicePriority",
    "HaConfigurationsGroupModeActivePassive",
    "HaConfigurationsGroupModeActivePassivePassiveLinkState",
    "HaConfigurationsGroupMonitoring",
    "HaConfigurationsGroupMonitoringLinkMonitoring",
    "HaConfigurationsGroupMonitoringLinkMonitoringFailureCondition",
    "HaConfigurationsGroupMonitoringLinkMonitoringLinkGroupItem",
    "HaConfigurationsGroupMonitoringLinkMonitoringLinkGroupItemFailureCondition",
    "HaConfigurationsGroupMonitoringPathMonitoring",
    "HaConfigurationsGroupMonitoringPathMonitoringFailureCondition",
    "HaConfigurationsGroupMonitoringPathMonitoringPathGroup",
    "HaConfigurationsGroupMonitoringPathMonitoringPathGroupLogicalRouterItem",
    "HaConfigurationsGroupMonitoringPathMonitoringPathGroupLogicalRouterItemDestinationIpGroupItem",
    "HaConfigurationsGroupMonitoringPathMonitoringPathGroupLogicalRouterItemDestinationIpGroupItemFailureCondition",
    "HaConfigurationsGroupMonitoringPathMonitoringPathGroupLogicalRouterItemFailureCondition",
    "HaConfigurationsGroupMonitoringPathMonitoringPathGroupVlanItem",
    "HaConfigurationsGroupMonitoringPathMonitoringPathGroupVlanItemDestinationIpGroupItem",
    "HaConfigurationsGroupMonitoringPathMonitoringPathGroupVlanItemDestinationIpGroupItemFailureCondition",
    "HaConfigurationsGroupMonitoringPathMonitoringPathGroupVlanItemFailureCondition",
    "HaConfigurationsGroupStateSynchronization",
    "HaConfigurationsGroupStateSynchronizationHa2KeepAlive",
    "HaConfigurationsGroupStateSynchronizationHa2KeepAliveAction",
    "HaConfigurationsGroupStateSynchronizationTransport",
    "HaConfigurationsInterface",
    "HaConfigurationsInterfaceHa1",
    "HaConfigurationsInterfaceHa1Backup",
    "HaConfigurationsInterfaceHa1BackupLinkDuplex",
    "HaConfigurationsInterfaceHa1BackupLinkSpeed",
    "HaConfigurationsInterfaceHa1Encryption",
    "HaConfigurationsInterfaceHa1LinkDuplex",
    "HaConfigurationsInterfaceHa1LinkSpeed",
    "HaConfigurationsInterfaceHa2",
    "HaConfigurationsInterfaceHa2Backup",
    "HaConfigurationsInterfaceHa2BackupLinkDuplex",
    "HaConfigurationsInterfaceHa2BackupLinkSpeed",
    "HaConfigurationsInterfaceHa2LinkDuplex",
    "HaConfigurationsInterfaceHa2LinkSpeed",
    "HaConfigurationsInterfaceHa3",
    "HaDevices",
    "HaDevicesDevice",
    "HaDevicesFolder",
    "HaDevicesHaDevicesItem",
    "HaDevicesSnippet",
    "ManagementInterface",
    "ManagementInterfaceDevice",
    "ManagementInterfaceFolder",
    "ManagementInterfaceManagementInterface",
    "ManagementInterfaceManagementInterfaceMgmtType",
    "ManagementInterfaceManagementInterfaceMgmtTypeDhcpClient",
    "ManagementInterfaceManagementInterfaceMgmtTypeDhcpClientDhcpClient",
    "ManagementInterfaceManagementInterfaceMgmtTypeStatic",
    "ManagementInterfaceManagementInterfacePermittedIpItem",
    "ManagementInterfaceManagementInterfaceService",
    "ManagementInterfaceManagementInterfaceSpeedDuplex",
    "ManagementInterfaceSnippet",
    "MotdBannerSettings",
    "MotdBannerSettingsDevice",
    "MotdBannerSettingsFolder",
    "MotdBannerSettingsMotdAndBanner",
    "MotdBannerSettingsMotdAndBannerSeverity",
    "MotdBannerSettingsSnippet",
    "MotdColor",
    "ServiceRoute",
    "ServiceRouteDevice",
    "ServiceRouteFolder",
    "ServiceRouteRoute",
    "ServiceRouteRouteDestinationItem",
    "ServiceRouteRouteDestinationItemSource",
    "ServiceRouteRouteServiceItem",
    "ServiceRouteRouteServiceItemName",
    "ServiceRouteRouteServiceItemSource",
    "ServiceRouteRouteServiceItemSourceSource",
    "ServiceRouteRouteServiceItemSourceV6",
    "ServiceRouteRouteServiceItemSourceV6SourceV6",
    "ServiceRouteSnippet",
    "ServiceSettings",
    "ServiceSettingsDevice",
    "ServiceSettingsFolder",
    "ServiceSettingsServices",
    "ServiceSettingsServicesDnsSetting",
    "ServiceSettingsServicesDnsSettingDnsProxyObject",
    "ServiceSettingsServicesDnsSettingServers",
    "ServiceSettingsServicesDnsSettingServersServers",
    "ServiceSettingsServicesNtpServers",
    "ServiceSettingsServicesNtpServersPrimaryNtpServer",
    "ServiceSettingsServicesNtpServersPrimaryNtpServerAuthenticationType",
    "ServiceSettingsServicesNtpServersPrimaryNtpServerAuthenticationTypeAutokey",
    "ServiceSettingsServicesNtpServersPrimaryNtpServerAuthenticationTypeNone",
    "ServiceSettingsServicesNtpServersPrimaryNtpServerAuthenticationTypeSymmetricKey",
    "ServiceSettingsServicesNtpServersPrimaryNtpServerAuthenticationTypeSymmetricKeySymmetricKey",
    "ServiceSettingsServicesNtpServersPrimaryNtpServerAuthenticationTypeSymmetricKeySymmetricKeyAlgorithm",
    "ServiceSettingsServicesNtpServersPrimaryNtpServerAuthenticationTypeSymmetricKeySymmetricKeyAlgorithmMd5",
    "ServiceSettingsServicesNtpServersPrimaryNtpServerAuthenticationTypeSymmetricKeySymmetricKeyAlgorithmSha1",
    "ServiceSettingsServicesNtpServersSecondaryNtpServer",
    "ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationType",
    "ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeAutokey",
    "ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeNone",
    "ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeSymmetricKey",
    "ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeSymmetricKeySymmetricKey",
    "ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeSymmetricKeySymmetricKeyAlgorithm",
    "ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeSymmetricKeySymmetricKeyAlgorithmMd5",
    "ServiceSettingsServicesNtpServersSecondaryNtpServerAuthenticationTypeSymmetricKeySymmetricKeyAlgorithmSha1",
    "ServiceSettingsSnippet",
    "SessionSettings",
    "SessionSettingsDevice",
    "SessionSettingsFolder",
    "SessionSettingsSessionSettings",
    "SessionSettingsSessionSettingsConfig",
    "SessionSettingsSessionSettingsIcmpv6RateLimit",
    "SessionSettingsSessionSettingsJumboFrame",
    "SessionSettingsSessionSettingsNat",
    "SessionSettingsSessionSettingsNat64",
    "SessionSettingsSessionSettingsNatDippOversub",
    "SessionSettingsSnippet",
    "SessionTimeouts",
    "SessionTimeoutsDevice",
    "SessionTimeoutsFolder",
    "SessionTimeoutsSessionTimeouts",
    "SessionTimeoutsSnippet",
    "TcpSettings",
    "TcpSettingsDevice",
    "TcpSettingsFolder",
    "TcpSettingsSnippet",
    "TcpSettingsTcp",
    "TcpSettingsTcpAsymmetricPath",
    "TcpSettingsTcpSiptcpCleartextProxy",
    "TcpSettingsTcpUrgentData",
    "UpdateSchedule",
    "UpdateScheduleDevice",
    "UpdateScheduleFolder",
    "UpdateScheduleSnippet",
    "UpdateScheduleUpdateSchedule",
    "UpdateScheduleUpdateScheduleAntiVirus",
    "UpdateScheduleUpdateScheduleAntiVirusRecurring",
    "UpdateScheduleUpdateScheduleAntiVirusRecurringDaily",
    "UpdateScheduleUpdateScheduleAntiVirusRecurringDailyDaily",
    "UpdateScheduleUpdateScheduleAntiVirusRecurringDailyDailyAction",
    "UpdateScheduleUpdateScheduleAntiVirusRecurringHourly",
    "UpdateScheduleUpdateScheduleAntiVirusRecurringHourlyHourly",
    "UpdateScheduleUpdateScheduleAntiVirusRecurringHourlyHourlyAction",
    "UpdateScheduleUpdateScheduleAntiVirusRecurringNone",
    "UpdateScheduleUpdateScheduleAntiVirusRecurringWeekly",
    "UpdateScheduleUpdateScheduleAntiVirusRecurringWeeklyWeekly",
    "UpdateScheduleUpdateScheduleAntiVirusRecurringWeeklyWeeklyAction",
    "UpdateScheduleUpdateScheduleAntiVirusRecurringWeeklyWeeklyDayOfWeek",
    "UpdateScheduleUpdateScheduleThreats",
    "UpdateScheduleUpdateScheduleThreatsRecurring",
    "UpdateScheduleUpdateScheduleThreatsRecurringDaily",
    "UpdateScheduleUpdateScheduleThreatsRecurringDailyDaily",
    "UpdateScheduleUpdateScheduleThreatsRecurringDailyDailyAction",
    "UpdateScheduleUpdateScheduleThreatsRecurringEvery30Mins",
    "UpdateScheduleUpdateScheduleThreatsRecurringEvery30MinsEvery30Mins",
    "UpdateScheduleUpdateScheduleThreatsRecurringEvery30MinsEvery30MinsAction",
    "UpdateScheduleUpdateScheduleThreatsRecurringHourly",
    "UpdateScheduleUpdateScheduleThreatsRecurringHourlyHourly",
    "UpdateScheduleUpdateScheduleThreatsRecurringHourlyHourlyAction",
    "UpdateScheduleUpdateScheduleThreatsRecurringNone",
    "UpdateScheduleUpdateScheduleThreatsRecurringWeekly",
    "UpdateScheduleUpdateScheduleThreatsRecurringWeeklyWeekly",
    "UpdateScheduleUpdateScheduleThreatsRecurringWeeklyWeeklyAction",
    "UpdateScheduleUpdateScheduleThreatsRecurringWeeklyWeeklyDayOfWeek",
    "UpdateScheduleUpdateScheduleWildfire",
    "UpdateScheduleUpdateScheduleWildfireRecurring",
    "UpdateScheduleUpdateScheduleWildfireRecurringEvery15Mins",
    "UpdateScheduleUpdateScheduleWildfireRecurringEvery15MinsEvery15Mins",
    "UpdateScheduleUpdateScheduleWildfireRecurringEvery15MinsEvery15MinsAction",
    "UpdateScheduleUpdateScheduleWildfireRecurringEvery30Mins",
    "UpdateScheduleUpdateScheduleWildfireRecurringEvery30MinsEvery30Mins",
    "UpdateScheduleUpdateScheduleWildfireRecurringEvery30MinsEvery30MinsAction",
    "UpdateScheduleUpdateScheduleWildfireRecurringEveryHour",
    "UpdateScheduleUpdateScheduleWildfireRecurringEveryHourEveryHour",
    "UpdateScheduleUpdateScheduleWildfireRecurringEveryHourEveryHourAction",
    "UpdateScheduleUpdateScheduleWildfireRecurringEveryMin",
    "UpdateScheduleUpdateScheduleWildfireRecurringEveryMinEveryMin",
    "UpdateScheduleUpdateScheduleWildfireRecurringEveryMinEveryMinAction",
    "UpdateScheduleUpdateScheduleWildfireRecurringNone",
    "UpdateScheduleUpdateScheduleWildfireRecurringRealTime",
    "VpnSettings",
    "VpnSettingsDevice",
    "VpnSettingsFolder",
    "VpnSettingsSnippet",
    "VpnSettingsVpn",
    "VpnSettingsVpnIkev2",
]
