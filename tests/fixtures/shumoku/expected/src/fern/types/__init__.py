



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .add_topology_source import AddTopologySource
    from .add_topology_source_data_source_id import AddTopologySourceDataSourceId
    from .add_topology_source_data_source_id_link_contribution import AddTopologySourceDataSourceIdLinkContribution
    from .add_topology_source_data_source_id_node_contribution import AddTopologySourceDataSourceIdNodeContribution
    from .add_topology_source_data_source_id_purpose import AddTopologySourceDataSourceIdPurpose
    from .add_topology_source_data_source_id_sync_mode import AddTopologySourceDataSourceIdSyncMode
    from .add_topology_source_type import AddTopologySourceType
    from .add_topology_source_type_purpose import AddTopologySourceTypePurpose
    from .add_topology_source_type_type import AddTopologySourceTypeType
    from .admin_status import AdminStatus
    from .admin_status_database import AdminStatusDatabase
    from .admin_status_plugins import AdminStatusPlugins
    from .admin_status_realtime import AdminStatusRealtime
    from .admin_status_schedulers import AdminStatusSchedulers
    from .admin_status_schedulers_discovery import AdminStatusSchedulersDiscovery
    from .admin_status_schedulers_metrics import AdminStatusSchedulersMetrics
    from .admin_status_status import AdminStatusStatus
    from .admin_status_topologies import AdminStatusTopologies
    from .alert import Alert
    from .alert_list import AlertList
    from .alert_severity import AlertSeverity
    from .alert_status import AlertStatus
    from .attached_topology_list import AttachedTopologyList
    from .attached_topology_list_item import AttachedTopologyListItem
    from .auth_status import AuthStatus
    from .auth_status_auth_method import AuthStatusAuthMethod
    from .auth_status_permissions_item import AuthStatusPermissionsItem
    from .auth_status_role import AuthStatusRole
    from .auth_success import AuthSuccess
    from .build_info import BuildInfo
    from .build_info_channel import BuildInfoChannel
    from .build_info_deployment import BuildInfoDeployment
    from .config_options_result import ConfigOptionsResult
    from .config_options_result_options_item import ConfigOptionsResultOptionsItem
    from .connection_info_result import ConnectionInfoResult
    from .connection_info_result_items_item import ConnectionInfoResultItemsItem
    from .connection_result import ConnectionResult
    from .dashboard import Dashboard
    from .dashboard_list import DashboardList
    from .dashboard_share_result import DashboardShareResult
    from .data_source import DataSource
    from .data_source_list import DataSourceList
    from .data_source_plugin import DataSourcePlugin
    from .data_source_plugin_config_schema import DataSourcePluginConfigSchema
    from .data_source_plugin_config_schema_type import DataSourcePluginConfigSchemaType
    from .data_source_plugin_list import DataSourcePluginList
    from .data_source_plugin_options_schema import DataSourcePluginOptionsSchema
    from .data_source_plugin_options_schema_type import DataSourcePluginOptionsSchemaType
    from .data_source_scan_result import DataSourceScanResult
    from .data_source_status import DataSourceStatus
    from .delete_data_source_result import DeleteDataSourceResult
    from .delete_topology_result import DeleteTopologyResult
    from .discovered_metric import DiscoveredMetric
    from .discovered_metric_list import DiscoveredMetricList
    from .discovered_metric_value import DiscoveredMetricValue
    from .discovery_policy import DiscoveryPolicy
    from .discovery_policy_configs_value_item import (
        DiscoveryPolicyConfigsValueItem,
        DiscoveryPolicyConfigsValueItem_Access,
        DiscoveryPolicyConfigsValueItem_Policy,
    )
    from .discovery_policy_configs_value_item_access import DiscoveryPolicyConfigsValueItemAccess
    from .discovery_policy_configs_value_item_access_protocol import DiscoveryPolicyConfigsValueItemAccessProtocol
    from .discovery_policy_configs_value_item_policy import DiscoveryPolicyConfigsValueItemPolicy
    from .discovery_policy_configs_value_item_policy_mode import DiscoveryPolicyConfigsValueItemPolicyMode
    from .discovery_policy_nodes_value import DiscoveryPolicyNodesValue
    from .discovery_policy_nodes_value_mode import DiscoveryPolicyNodesValueMode
    from .discovery_policy_nodes_value_source import DiscoveryPolicyNodesValueSource
    from .discovery_policy_nodes_value_source_community import DiscoveryPolicyNodesValueSourceCommunity
    from .discovery_policy_nodes_value_source_interval_ms import DiscoveryPolicyNodesValueSourceIntervalMs
    from .discovery_policy_nodes_value_source_mode import DiscoveryPolicyNodesValueSourceMode
    from .discovery_policy_runtime_default import DiscoveryPolicyRuntimeDefault
    from .discovery_policy_runtime_default_mode import DiscoveryPolicyRuntimeDefaultMode
    from .discovery_policy_subgraphs_value_item import (
        DiscoveryPolicySubgraphsValueItem,
        DiscoveryPolicySubgraphsValueItem_Access,
        DiscoveryPolicySubgraphsValueItem_Policy,
    )
    from .discovery_policy_subgraphs_value_item_access import DiscoveryPolicySubgraphsValueItemAccess
    from .discovery_policy_subgraphs_value_item_access_protocol import DiscoveryPolicySubgraphsValueItemAccessProtocol
    from .discovery_policy_subgraphs_value_item_policy import DiscoveryPolicySubgraphsValueItemPolicy
    from .discovery_policy_subgraphs_value_item_policy_mode import DiscoveryPolicySubgraphsValueItemPolicyMode
    from .error import Error
    from .filter_options import FilterOptions
    from .filter_options_sites_item import FilterOptionsSitesItem
    from .filter_options_tags_item import FilterOptionsTagsItem
    from .health import Health
    from .health_status import HealthStatus
    from .host import Host
    from .host_identity import HostIdentity
    from .host_item import HostItem
    from .host_item_direction import HostItemDirection
    from .host_item_interface_identity import HostItemInterfaceIdentity
    from .host_item_list import HostItemList
    from .host_list import HostList
    from .host_status import HostStatus
    from .interface_neighbor import InterfaceNeighbor
    from .interface_neighbor_list import InterfaceNeighborList
    from .interface_neighbor_local_interface_identity import InterfaceNeighborLocalInterfaceIdentity
    from .latest_topology_snapshot import LatestTopologySnapshot
    from .latest_topology_snapshot_graph import LatestTopologySnapshotGraph
    from .latest_topology_snapshot_status import LatestTopologySnapshotStatus
    from .mapping_success import MappingSuccess
    from .metrics_mapping import MetricsMapping
    from .metrics_mapping_links_value import MetricsMappingLinksValue
    from .metrics_mapping_nodes_value import MetricsMappingNodesValue
    from .native_api_result import NativeApiResult
    from .network_graph import NetworkGraph
    from .ok_result import OkResult
    from .parsed_topology import ParsedTopology
    from .parsed_topology_layout import ParsedTopologyLayout
    from .parsed_topology_layout_bounds import ParsedTopologyLayoutBounds
    from .parsed_topology_layout_nodes_value import ParsedTopologyLayoutNodesValue
    from .password_request import PasswordRequest
    from .plugin_config_property import PluginConfigProperty
    from .plugin_config_property_enum_item import PluginConfigPropertyEnumItem
    from .plugin_config_property_format import PluginConfigPropertyFormat
    from .plugin_config_property_items import PluginConfigPropertyItems
    from .plugin_config_property_items_type import PluginConfigPropertyItemsType
    from .plugin_config_property_one_of_item import PluginConfigPropertyOneOfItem
    from .plugin_config_property_one_of_item_const import PluginConfigPropertyOneOfItemConst
    from .plugin_config_property_required_when import PluginConfigPropertyRequiredWhen
    from .plugin_config_property_required_when_equals import PluginConfigPropertyRequiredWhenEquals
    from .plugin_config_property_scope import PluginConfigPropertyScope
    from .plugin_config_property_scope_kind import PluginConfigPropertyScopeKind
    from .plugin_config_property_type import PluginConfigPropertyType
    from .plugin_config_property_visible_when import PluginConfigPropertyVisibleWhen
    from .plugin_config_property_visible_when_equals import PluginConfigPropertyVisibleWhenEquals
    from .plugin_info import PluginInfo
    from .plugin_info_config_schema import PluginInfoConfigSchema
    from .plugin_info_config_schema_type import PluginInfoConfigSchemaType
    from .plugin_info_options_schema import PluginInfoOptionsSchema
    from .plugin_info_options_schema_type import PluginInfoOptionsSchemaType
    from .plugin_list import PluginList
    from .plugin_manifest import PluginManifest
    from .plugin_manifest_config_schema import PluginManifestConfigSchema
    from .plugin_manifest_config_schema_type import PluginManifestConfigSchemaType
    from .plugin_manifest_options_schema import PluginManifestOptionsSchema
    from .plugin_manifest_options_schema_type import PluginManifestOptionsSchemaType
    from .plugin_success import PluginSuccess
    from .public_alert import PublicAlert
    from .public_alert_severity import PublicAlertSeverity
    from .public_alert_status import PublicAlertStatus
    from .public_dashboard import PublicDashboard
    from .public_topology_metadata import PublicTopologyMetadata
    from .reload_plugins_result import ReloadPluginsResult
    from .resolved_topology import ResolvedTopology
    from .setting import Setting
    from .settings import Settings
    from .settings_success import SettingsSuccess
    from .share_topology_result import ShareTopologyResult
    from .snapshot import Snapshot
    from .snapshot_status import SnapshotStatus
    from .started_topology_sync_job_result import StartedTopologySyncJobResult
    from .success import Success
    from .sync_topology_source_result import SyncTopologySourceResult
    from .sync_topology_source_result_snapshot import SyncTopologySourceResultSnapshot
    from .sync_topology_source_result_snapshot_graph import SyncTopologySourceResultSnapshotGraph
    from .sync_topology_source_result_snapshot_status import SyncTopologySourceResultSnapshotStatus
    from .system_info import SystemInfo
    from .topology import Topology
    from .topology_composition import TopologyComposition
    from .topology_composition_composition_mode import TopologyCompositionCompositionMode
    from .topology_composition_mode import TopologyCompositionMode
    from .topology_composition_scope import TopologyCompositionScope
    from .topology_composition_scope_exclude_item import TopologyCompositionScopeExcludeItem
    from .topology_composition_scope_exclude_item_attr import TopologyCompositionScopeExcludeItemAttr
    from .topology_composition_scope_include_item import TopologyCompositionScopeIncludeItem
    from .topology_composition_scope_include_item_attr import TopologyCompositionScopeIncludeItemAttr
    from .topology_composition_scope_mode import TopologyCompositionScopeMode
    from .topology_context import TopologyContext
    from .topology_context_edges_item import TopologyContextEdgesItem
    from .topology_context_edges_item_from import TopologyContextEdgesItemFrom
    from .topology_context_edges_item_from_port_info import TopologyContextEdgesItemFromPortInfo
    from .topology_context_edges_item_to import TopologyContextEdgesItemTo
    from .topology_context_edges_item_to_port_info import TopologyContextEdgesItemToPortInfo
    from .topology_context_nodes_item import TopologyContextNodesItem
    from .topology_context_nodes_item_identity import TopologyContextNodesItemIdentity
    from .topology_data_source import TopologyDataSource
    from .topology_data_source_link_contribution import TopologyDataSourceLinkContribution
    from .topology_data_source_node_contribution import TopologyDataSourceNodeContribution
    from .topology_data_source_purpose import TopologyDataSourcePurpose
    from .topology_data_source_sync_mode import TopologyDataSourceSyncMode
    from .topology_deriving import TopologyDeriving
    from .topology_display_settings import TopologyDisplaySettings
    from .topology_display_settings_edge_style import TopologyDisplaySettingsEdgeStyle
    from .topology_display_settings_spline_mode import TopologyDisplaySettingsSplineMode
    from .topology_graph import TopologyGraph
    from .topology_list import TopologyList
    from .topology_observation import TopologyObservation
    from .topology_observation_status import TopologyObservationStatus
    from .topology_render import TopologyRender
    from .topology_render_css import TopologyRenderCss
    from .topology_render_css_view_box import TopologyRenderCssViewBox
    from .topology_render_root_sheet_id import TopologyRenderRootSheetId
    from .topology_render_root_sheet_id_sheets_value import TopologyRenderRootSheetIdSheetsValue
    from .topology_render_root_sheet_id_sheets_value_view_box import TopologyRenderRootSheetIdSheetsValueViewBox
    from .topology_scope import TopologyScope
    from .topology_scope_exclude_item import TopologyScopeExcludeItem
    from .topology_scope_exclude_item_attr import TopologyScopeExcludeItemAttr
    from .topology_scope_include_item import TopologyScopeIncludeItem
    from .topology_scope_include_item_attr import TopologyScopeIncludeItemAttr
    from .topology_scope_mode import TopologyScopeMode
    from .topology_source_success import TopologySourceSuccess
    from .topology_sync_job import TopologySyncJob
    from .topology_sync_job_result import TopologySyncJobResult
    from .topology_sync_job_result_job import TopologySyncJobResultJob
    from .topology_sync_job_result_job_state import TopologySyncJobResultJobState
    from .topology_sync_job_result_job_steps_item import TopologySyncJobResultJobStepsItem
    from .topology_sync_job_result_job_steps_item_status import TopologySyncJobResultJobStepsItemStatus
    from .topology_sync_job_state import TopologySyncJobState
    from .topology_sync_job_steps_item import TopologySyncJobStepsItem
    from .topology_sync_job_steps_item_status import TopologySyncJobStepsItemStatus
    from .topology_view import TopologyView
    from .unshare_topology_result import UnshareTopologyResult
    from .update_info import UpdateInfo
    from .update_info_status import UpdateInfoStatus
    from .webhook_health import WebhookHealth
    from .webhook_health_status import WebhookHealthStatus
    from .webhook_result import WebhookResult
    from .webhook_result_alert_count import WebhookResultAlertCount
    from .webhook_result_link_count import WebhookResultLinkCount
_dynamic_imports: typing.Dict[str, str] = {
    "AddTopologySource": ".add_topology_source",
    "AddTopologySourceDataSourceId": ".add_topology_source_data_source_id",
    "AddTopologySourceDataSourceIdLinkContribution": ".add_topology_source_data_source_id_link_contribution",
    "AddTopologySourceDataSourceIdNodeContribution": ".add_topology_source_data_source_id_node_contribution",
    "AddTopologySourceDataSourceIdPurpose": ".add_topology_source_data_source_id_purpose",
    "AddTopologySourceDataSourceIdSyncMode": ".add_topology_source_data_source_id_sync_mode",
    "AddTopologySourceType": ".add_topology_source_type",
    "AddTopologySourceTypePurpose": ".add_topology_source_type_purpose",
    "AddTopologySourceTypeType": ".add_topology_source_type_type",
    "AdminStatus": ".admin_status",
    "AdminStatusDatabase": ".admin_status_database",
    "AdminStatusPlugins": ".admin_status_plugins",
    "AdminStatusRealtime": ".admin_status_realtime",
    "AdminStatusSchedulers": ".admin_status_schedulers",
    "AdminStatusSchedulersDiscovery": ".admin_status_schedulers_discovery",
    "AdminStatusSchedulersMetrics": ".admin_status_schedulers_metrics",
    "AdminStatusStatus": ".admin_status_status",
    "AdminStatusTopologies": ".admin_status_topologies",
    "Alert": ".alert",
    "AlertList": ".alert_list",
    "AlertSeverity": ".alert_severity",
    "AlertStatus": ".alert_status",
    "AttachedTopologyList": ".attached_topology_list",
    "AttachedTopologyListItem": ".attached_topology_list_item",
    "AuthStatus": ".auth_status",
    "AuthStatusAuthMethod": ".auth_status_auth_method",
    "AuthStatusPermissionsItem": ".auth_status_permissions_item",
    "AuthStatusRole": ".auth_status_role",
    "AuthSuccess": ".auth_success",
    "BuildInfo": ".build_info",
    "BuildInfoChannel": ".build_info_channel",
    "BuildInfoDeployment": ".build_info_deployment",
    "ConfigOptionsResult": ".config_options_result",
    "ConfigOptionsResultOptionsItem": ".config_options_result_options_item",
    "ConnectionInfoResult": ".connection_info_result",
    "ConnectionInfoResultItemsItem": ".connection_info_result_items_item",
    "ConnectionResult": ".connection_result",
    "Dashboard": ".dashboard",
    "DashboardList": ".dashboard_list",
    "DashboardShareResult": ".dashboard_share_result",
    "DataSource": ".data_source",
    "DataSourceList": ".data_source_list",
    "DataSourcePlugin": ".data_source_plugin",
    "DataSourcePluginConfigSchema": ".data_source_plugin_config_schema",
    "DataSourcePluginConfigSchemaType": ".data_source_plugin_config_schema_type",
    "DataSourcePluginList": ".data_source_plugin_list",
    "DataSourcePluginOptionsSchema": ".data_source_plugin_options_schema",
    "DataSourcePluginOptionsSchemaType": ".data_source_plugin_options_schema_type",
    "DataSourceScanResult": ".data_source_scan_result",
    "DataSourceStatus": ".data_source_status",
    "DeleteDataSourceResult": ".delete_data_source_result",
    "DeleteTopologyResult": ".delete_topology_result",
    "DiscoveredMetric": ".discovered_metric",
    "DiscoveredMetricList": ".discovered_metric_list",
    "DiscoveredMetricValue": ".discovered_metric_value",
    "DiscoveryPolicy": ".discovery_policy",
    "DiscoveryPolicyConfigsValueItem": ".discovery_policy_configs_value_item",
    "DiscoveryPolicyConfigsValueItemAccess": ".discovery_policy_configs_value_item_access",
    "DiscoveryPolicyConfigsValueItemAccessProtocol": ".discovery_policy_configs_value_item_access_protocol",
    "DiscoveryPolicyConfigsValueItemPolicy": ".discovery_policy_configs_value_item_policy",
    "DiscoveryPolicyConfigsValueItemPolicyMode": ".discovery_policy_configs_value_item_policy_mode",
    "DiscoveryPolicyConfigsValueItem_Access": ".discovery_policy_configs_value_item",
    "DiscoveryPolicyConfigsValueItem_Policy": ".discovery_policy_configs_value_item",
    "DiscoveryPolicyNodesValue": ".discovery_policy_nodes_value",
    "DiscoveryPolicyNodesValueMode": ".discovery_policy_nodes_value_mode",
    "DiscoveryPolicyNodesValueSource": ".discovery_policy_nodes_value_source",
    "DiscoveryPolicyNodesValueSourceCommunity": ".discovery_policy_nodes_value_source_community",
    "DiscoveryPolicyNodesValueSourceIntervalMs": ".discovery_policy_nodes_value_source_interval_ms",
    "DiscoveryPolicyNodesValueSourceMode": ".discovery_policy_nodes_value_source_mode",
    "DiscoveryPolicyRuntimeDefault": ".discovery_policy_runtime_default",
    "DiscoveryPolicyRuntimeDefaultMode": ".discovery_policy_runtime_default_mode",
    "DiscoveryPolicySubgraphsValueItem": ".discovery_policy_subgraphs_value_item",
    "DiscoveryPolicySubgraphsValueItemAccess": ".discovery_policy_subgraphs_value_item_access",
    "DiscoveryPolicySubgraphsValueItemAccessProtocol": ".discovery_policy_subgraphs_value_item_access_protocol",
    "DiscoveryPolicySubgraphsValueItemPolicy": ".discovery_policy_subgraphs_value_item_policy",
    "DiscoveryPolicySubgraphsValueItemPolicyMode": ".discovery_policy_subgraphs_value_item_policy_mode",
    "DiscoveryPolicySubgraphsValueItem_Access": ".discovery_policy_subgraphs_value_item",
    "DiscoveryPolicySubgraphsValueItem_Policy": ".discovery_policy_subgraphs_value_item",
    "Error": ".error",
    "FilterOptions": ".filter_options",
    "FilterOptionsSitesItem": ".filter_options_sites_item",
    "FilterOptionsTagsItem": ".filter_options_tags_item",
    "Health": ".health",
    "HealthStatus": ".health_status",
    "Host": ".host",
    "HostIdentity": ".host_identity",
    "HostItem": ".host_item",
    "HostItemDirection": ".host_item_direction",
    "HostItemInterfaceIdentity": ".host_item_interface_identity",
    "HostItemList": ".host_item_list",
    "HostList": ".host_list",
    "HostStatus": ".host_status",
    "InterfaceNeighbor": ".interface_neighbor",
    "InterfaceNeighborList": ".interface_neighbor_list",
    "InterfaceNeighborLocalInterfaceIdentity": ".interface_neighbor_local_interface_identity",
    "LatestTopologySnapshot": ".latest_topology_snapshot",
    "LatestTopologySnapshotGraph": ".latest_topology_snapshot_graph",
    "LatestTopologySnapshotStatus": ".latest_topology_snapshot_status",
    "MappingSuccess": ".mapping_success",
    "MetricsMapping": ".metrics_mapping",
    "MetricsMappingLinksValue": ".metrics_mapping_links_value",
    "MetricsMappingNodesValue": ".metrics_mapping_nodes_value",
    "NativeApiResult": ".native_api_result",
    "NetworkGraph": ".network_graph",
    "OkResult": ".ok_result",
    "ParsedTopology": ".parsed_topology",
    "ParsedTopologyLayout": ".parsed_topology_layout",
    "ParsedTopologyLayoutBounds": ".parsed_topology_layout_bounds",
    "ParsedTopologyLayoutNodesValue": ".parsed_topology_layout_nodes_value",
    "PasswordRequest": ".password_request",
    "PluginConfigProperty": ".plugin_config_property",
    "PluginConfigPropertyEnumItem": ".plugin_config_property_enum_item",
    "PluginConfigPropertyFormat": ".plugin_config_property_format",
    "PluginConfigPropertyItems": ".plugin_config_property_items",
    "PluginConfigPropertyItemsType": ".plugin_config_property_items_type",
    "PluginConfigPropertyOneOfItem": ".plugin_config_property_one_of_item",
    "PluginConfigPropertyOneOfItemConst": ".plugin_config_property_one_of_item_const",
    "PluginConfigPropertyRequiredWhen": ".plugin_config_property_required_when",
    "PluginConfigPropertyRequiredWhenEquals": ".plugin_config_property_required_when_equals",
    "PluginConfigPropertyScope": ".plugin_config_property_scope",
    "PluginConfigPropertyScopeKind": ".plugin_config_property_scope_kind",
    "PluginConfigPropertyType": ".plugin_config_property_type",
    "PluginConfigPropertyVisibleWhen": ".plugin_config_property_visible_when",
    "PluginConfigPropertyVisibleWhenEquals": ".plugin_config_property_visible_when_equals",
    "PluginInfo": ".plugin_info",
    "PluginInfoConfigSchema": ".plugin_info_config_schema",
    "PluginInfoConfigSchemaType": ".plugin_info_config_schema_type",
    "PluginInfoOptionsSchema": ".plugin_info_options_schema",
    "PluginInfoOptionsSchemaType": ".plugin_info_options_schema_type",
    "PluginList": ".plugin_list",
    "PluginManifest": ".plugin_manifest",
    "PluginManifestConfigSchema": ".plugin_manifest_config_schema",
    "PluginManifestConfigSchemaType": ".plugin_manifest_config_schema_type",
    "PluginManifestOptionsSchema": ".plugin_manifest_options_schema",
    "PluginManifestOptionsSchemaType": ".plugin_manifest_options_schema_type",
    "PluginSuccess": ".plugin_success",
    "PublicAlert": ".public_alert",
    "PublicAlertSeverity": ".public_alert_severity",
    "PublicAlertStatus": ".public_alert_status",
    "PublicDashboard": ".public_dashboard",
    "PublicTopologyMetadata": ".public_topology_metadata",
    "ReloadPluginsResult": ".reload_plugins_result",
    "ResolvedTopology": ".resolved_topology",
    "Setting": ".setting",
    "Settings": ".settings",
    "SettingsSuccess": ".settings_success",
    "ShareTopologyResult": ".share_topology_result",
    "Snapshot": ".snapshot",
    "SnapshotStatus": ".snapshot_status",
    "StartedTopologySyncJobResult": ".started_topology_sync_job_result",
    "Success": ".success",
    "SyncTopologySourceResult": ".sync_topology_source_result",
    "SyncTopologySourceResultSnapshot": ".sync_topology_source_result_snapshot",
    "SyncTopologySourceResultSnapshotGraph": ".sync_topology_source_result_snapshot_graph",
    "SyncTopologySourceResultSnapshotStatus": ".sync_topology_source_result_snapshot_status",
    "SystemInfo": ".system_info",
    "Topology": ".topology",
    "TopologyComposition": ".topology_composition",
    "TopologyCompositionCompositionMode": ".topology_composition_composition_mode",
    "TopologyCompositionMode": ".topology_composition_mode",
    "TopologyCompositionScope": ".topology_composition_scope",
    "TopologyCompositionScopeExcludeItem": ".topology_composition_scope_exclude_item",
    "TopologyCompositionScopeExcludeItemAttr": ".topology_composition_scope_exclude_item_attr",
    "TopologyCompositionScopeIncludeItem": ".topology_composition_scope_include_item",
    "TopologyCompositionScopeIncludeItemAttr": ".topology_composition_scope_include_item_attr",
    "TopologyCompositionScopeMode": ".topology_composition_scope_mode",
    "TopologyContext": ".topology_context",
    "TopologyContextEdgesItem": ".topology_context_edges_item",
    "TopologyContextEdgesItemFrom": ".topology_context_edges_item_from",
    "TopologyContextEdgesItemFromPortInfo": ".topology_context_edges_item_from_port_info",
    "TopologyContextEdgesItemTo": ".topology_context_edges_item_to",
    "TopologyContextEdgesItemToPortInfo": ".topology_context_edges_item_to_port_info",
    "TopologyContextNodesItem": ".topology_context_nodes_item",
    "TopologyContextNodesItemIdentity": ".topology_context_nodes_item_identity",
    "TopologyDataSource": ".topology_data_source",
    "TopologyDataSourceLinkContribution": ".topology_data_source_link_contribution",
    "TopologyDataSourceNodeContribution": ".topology_data_source_node_contribution",
    "TopologyDataSourcePurpose": ".topology_data_source_purpose",
    "TopologyDataSourceSyncMode": ".topology_data_source_sync_mode",
    "TopologyDeriving": ".topology_deriving",
    "TopologyDisplaySettings": ".topology_display_settings",
    "TopologyDisplaySettingsEdgeStyle": ".topology_display_settings_edge_style",
    "TopologyDisplaySettingsSplineMode": ".topology_display_settings_spline_mode",
    "TopologyGraph": ".topology_graph",
    "TopologyList": ".topology_list",
    "TopologyObservation": ".topology_observation",
    "TopologyObservationStatus": ".topology_observation_status",
    "TopologyRender": ".topology_render",
    "TopologyRenderCss": ".topology_render_css",
    "TopologyRenderCssViewBox": ".topology_render_css_view_box",
    "TopologyRenderRootSheetId": ".topology_render_root_sheet_id",
    "TopologyRenderRootSheetIdSheetsValue": ".topology_render_root_sheet_id_sheets_value",
    "TopologyRenderRootSheetIdSheetsValueViewBox": ".topology_render_root_sheet_id_sheets_value_view_box",
    "TopologyScope": ".topology_scope",
    "TopologyScopeExcludeItem": ".topology_scope_exclude_item",
    "TopologyScopeExcludeItemAttr": ".topology_scope_exclude_item_attr",
    "TopologyScopeIncludeItem": ".topology_scope_include_item",
    "TopologyScopeIncludeItemAttr": ".topology_scope_include_item_attr",
    "TopologyScopeMode": ".topology_scope_mode",
    "TopologySourceSuccess": ".topology_source_success",
    "TopologySyncJob": ".topology_sync_job",
    "TopologySyncJobResult": ".topology_sync_job_result",
    "TopologySyncJobResultJob": ".topology_sync_job_result_job",
    "TopologySyncJobResultJobState": ".topology_sync_job_result_job_state",
    "TopologySyncJobResultJobStepsItem": ".topology_sync_job_result_job_steps_item",
    "TopologySyncJobResultJobStepsItemStatus": ".topology_sync_job_result_job_steps_item_status",
    "TopologySyncJobState": ".topology_sync_job_state",
    "TopologySyncJobStepsItem": ".topology_sync_job_steps_item",
    "TopologySyncJobStepsItemStatus": ".topology_sync_job_steps_item_status",
    "TopologyView": ".topology_view",
    "UnshareTopologyResult": ".unshare_topology_result",
    "UpdateInfo": ".update_info",
    "UpdateInfoStatus": ".update_info_status",
    "WebhookHealth": ".webhook_health",
    "WebhookHealthStatus": ".webhook_health_status",
    "WebhookResult": ".webhook_result",
    "WebhookResultAlertCount": ".webhook_result_alert_count",
    "WebhookResultLinkCount": ".webhook_result_link_count",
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
    "AddTopologySource",
    "AddTopologySourceDataSourceId",
    "AddTopologySourceDataSourceIdLinkContribution",
    "AddTopologySourceDataSourceIdNodeContribution",
    "AddTopologySourceDataSourceIdPurpose",
    "AddTopologySourceDataSourceIdSyncMode",
    "AddTopologySourceType",
    "AddTopologySourceTypePurpose",
    "AddTopologySourceTypeType",
    "AdminStatus",
    "AdminStatusDatabase",
    "AdminStatusPlugins",
    "AdminStatusRealtime",
    "AdminStatusSchedulers",
    "AdminStatusSchedulersDiscovery",
    "AdminStatusSchedulersMetrics",
    "AdminStatusStatus",
    "AdminStatusTopologies",
    "Alert",
    "AlertList",
    "AlertSeverity",
    "AlertStatus",
    "AttachedTopologyList",
    "AttachedTopologyListItem",
    "AuthStatus",
    "AuthStatusAuthMethod",
    "AuthStatusPermissionsItem",
    "AuthStatusRole",
    "AuthSuccess",
    "BuildInfo",
    "BuildInfoChannel",
    "BuildInfoDeployment",
    "ConfigOptionsResult",
    "ConfigOptionsResultOptionsItem",
    "ConnectionInfoResult",
    "ConnectionInfoResultItemsItem",
    "ConnectionResult",
    "Dashboard",
    "DashboardList",
    "DashboardShareResult",
    "DataSource",
    "DataSourceList",
    "DataSourcePlugin",
    "DataSourcePluginConfigSchema",
    "DataSourcePluginConfigSchemaType",
    "DataSourcePluginList",
    "DataSourcePluginOptionsSchema",
    "DataSourcePluginOptionsSchemaType",
    "DataSourceScanResult",
    "DataSourceStatus",
    "DeleteDataSourceResult",
    "DeleteTopologyResult",
    "DiscoveredMetric",
    "DiscoveredMetricList",
    "DiscoveredMetricValue",
    "DiscoveryPolicy",
    "DiscoveryPolicyConfigsValueItem",
    "DiscoveryPolicyConfigsValueItemAccess",
    "DiscoveryPolicyConfigsValueItemAccessProtocol",
    "DiscoveryPolicyConfigsValueItemPolicy",
    "DiscoveryPolicyConfigsValueItemPolicyMode",
    "DiscoveryPolicyConfigsValueItem_Access",
    "DiscoveryPolicyConfigsValueItem_Policy",
    "DiscoveryPolicyNodesValue",
    "DiscoveryPolicyNodesValueMode",
    "DiscoveryPolicyNodesValueSource",
    "DiscoveryPolicyNodesValueSourceCommunity",
    "DiscoveryPolicyNodesValueSourceIntervalMs",
    "DiscoveryPolicyNodesValueSourceMode",
    "DiscoveryPolicyRuntimeDefault",
    "DiscoveryPolicyRuntimeDefaultMode",
    "DiscoveryPolicySubgraphsValueItem",
    "DiscoveryPolicySubgraphsValueItemAccess",
    "DiscoveryPolicySubgraphsValueItemAccessProtocol",
    "DiscoveryPolicySubgraphsValueItemPolicy",
    "DiscoveryPolicySubgraphsValueItemPolicyMode",
    "DiscoveryPolicySubgraphsValueItem_Access",
    "DiscoveryPolicySubgraphsValueItem_Policy",
    "Error",
    "FilterOptions",
    "FilterOptionsSitesItem",
    "FilterOptionsTagsItem",
    "Health",
    "HealthStatus",
    "Host",
    "HostIdentity",
    "HostItem",
    "HostItemDirection",
    "HostItemInterfaceIdentity",
    "HostItemList",
    "HostList",
    "HostStatus",
    "InterfaceNeighbor",
    "InterfaceNeighborList",
    "InterfaceNeighborLocalInterfaceIdentity",
    "LatestTopologySnapshot",
    "LatestTopologySnapshotGraph",
    "LatestTopologySnapshotStatus",
    "MappingSuccess",
    "MetricsMapping",
    "MetricsMappingLinksValue",
    "MetricsMappingNodesValue",
    "NativeApiResult",
    "NetworkGraph",
    "OkResult",
    "ParsedTopology",
    "ParsedTopologyLayout",
    "ParsedTopologyLayoutBounds",
    "ParsedTopologyLayoutNodesValue",
    "PasswordRequest",
    "PluginConfigProperty",
    "PluginConfigPropertyEnumItem",
    "PluginConfigPropertyFormat",
    "PluginConfigPropertyItems",
    "PluginConfigPropertyItemsType",
    "PluginConfigPropertyOneOfItem",
    "PluginConfigPropertyOneOfItemConst",
    "PluginConfigPropertyRequiredWhen",
    "PluginConfigPropertyRequiredWhenEquals",
    "PluginConfigPropertyScope",
    "PluginConfigPropertyScopeKind",
    "PluginConfigPropertyType",
    "PluginConfigPropertyVisibleWhen",
    "PluginConfigPropertyVisibleWhenEquals",
    "PluginInfo",
    "PluginInfoConfigSchema",
    "PluginInfoConfigSchemaType",
    "PluginInfoOptionsSchema",
    "PluginInfoOptionsSchemaType",
    "PluginList",
    "PluginManifest",
    "PluginManifestConfigSchema",
    "PluginManifestConfigSchemaType",
    "PluginManifestOptionsSchema",
    "PluginManifestOptionsSchemaType",
    "PluginSuccess",
    "PublicAlert",
    "PublicAlertSeverity",
    "PublicAlertStatus",
    "PublicDashboard",
    "PublicTopologyMetadata",
    "ReloadPluginsResult",
    "ResolvedTopology",
    "Setting",
    "Settings",
    "SettingsSuccess",
    "ShareTopologyResult",
    "Snapshot",
    "SnapshotStatus",
    "StartedTopologySyncJobResult",
    "Success",
    "SyncTopologySourceResult",
    "SyncTopologySourceResultSnapshot",
    "SyncTopologySourceResultSnapshotGraph",
    "SyncTopologySourceResultSnapshotStatus",
    "SystemInfo",
    "Topology",
    "TopologyComposition",
    "TopologyCompositionCompositionMode",
    "TopologyCompositionMode",
    "TopologyCompositionScope",
    "TopologyCompositionScopeExcludeItem",
    "TopologyCompositionScopeExcludeItemAttr",
    "TopologyCompositionScopeIncludeItem",
    "TopologyCompositionScopeIncludeItemAttr",
    "TopologyCompositionScopeMode",
    "TopologyContext",
    "TopologyContextEdgesItem",
    "TopologyContextEdgesItemFrom",
    "TopologyContextEdgesItemFromPortInfo",
    "TopologyContextEdgesItemTo",
    "TopologyContextEdgesItemToPortInfo",
    "TopologyContextNodesItem",
    "TopologyContextNodesItemIdentity",
    "TopologyDataSource",
    "TopologyDataSourceLinkContribution",
    "TopologyDataSourceNodeContribution",
    "TopologyDataSourcePurpose",
    "TopologyDataSourceSyncMode",
    "TopologyDeriving",
    "TopologyDisplaySettings",
    "TopologyDisplaySettingsEdgeStyle",
    "TopologyDisplaySettingsSplineMode",
    "TopologyGraph",
    "TopologyList",
    "TopologyObservation",
    "TopologyObservationStatus",
    "TopologyRender",
    "TopologyRenderCss",
    "TopologyRenderCssViewBox",
    "TopologyRenderRootSheetId",
    "TopologyRenderRootSheetIdSheetsValue",
    "TopologyRenderRootSheetIdSheetsValueViewBox",
    "TopologyScope",
    "TopologyScopeExcludeItem",
    "TopologyScopeExcludeItemAttr",
    "TopologyScopeIncludeItem",
    "TopologyScopeIncludeItemAttr",
    "TopologyScopeMode",
    "TopologySourceSuccess",
    "TopologySyncJob",
    "TopologySyncJobResult",
    "TopologySyncJobResultJob",
    "TopologySyncJobResultJobState",
    "TopologySyncJobResultJobStepsItem",
    "TopologySyncJobResultJobStepsItemStatus",
    "TopologySyncJobState",
    "TopologySyncJobStepsItem",
    "TopologySyncJobStepsItemStatus",
    "TopologyView",
    "UnshareTopologyResult",
    "UpdateInfo",
    "UpdateInfoStatus",
    "WebhookHealth",
    "WebhookHealthStatus",
    "WebhookResult",
    "WebhookResultAlertCount",
    "WebhookResultLinkCount",
]
