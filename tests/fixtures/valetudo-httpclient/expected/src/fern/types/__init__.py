



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .attachment_state_attribute import AttachmentStateAttribute
    from .attachment_state_attribute_type import AttachmentStateAttributeType
    from .attribute import Attribute
    from .basic_auth_config_dto import BasicAuthConfigDto
    from .battery_state_attribute import BatteryStateAttribute
    from .battery_state_attribute_flag import BatteryStateAttributeFlag
    from .configuration import Configuration
    from .configuration_log_level import ConfigurationLogLevel
    from .configuration_mqtt import ConfigurationMqtt
    from .configuration_mqtt_connection import ConfigurationMqttConnection
    from .configuration_mqtt_connection_authentication import ConfigurationMqttConnectionAuthentication
    from .configuration_mqtt_connection_authentication_client_certificate import (
        ConfigurationMqttConnectionAuthenticationClientCertificate,
    )
    from .configuration_mqtt_connection_authentication_credentials import (
        ConfigurationMqttConnectionAuthenticationCredentials,
    )
    from .configuration_mqtt_connection_tls import ConfigurationMqttConnectionTls
    from .configuration_mqtt_customizations import ConfigurationMqttCustomizations
    from .configuration_mqtt_identity import ConfigurationMqttIdentity
    from .configuration_mqtt_interfaces import ConfigurationMqttInterfaces
    from .configuration_mqtt_interfaces_homeassistant import ConfigurationMqttInterfacesHomeassistant
    from .configuration_mqtt_interfaces_homie import ConfigurationMqttInterfacesHomie
    from .configuration_mqtt_optional_exposed_capabilities_item import ConfigurationMqttOptionalExposedCapabilitiesItem
    from .configuration_network_advertisement import ConfigurationNetworkAdvertisement
    from .configuration_ntp_client import ConfigurationNtpClient
    from .configuration_oobe import ConfigurationOobe
    from .configuration_robot import ConfigurationRobot
    from .configuration_updater import ConfigurationUpdater
    from .configuration_updater_update_provider import ConfigurationUpdaterUpdateProvider
    from .configuration_updater_update_provider_type import ConfigurationUpdaterUpdateProviderType
    from .configuration_valetudo import ConfigurationValetudo
    from .configuration_valetudo_customizations import ConfigurationValetudoCustomizations
    from .configuration_webserver import ConfigurationWebserver
    from .configuration_webserver_basic_auth import ConfigurationWebserverBasicAuth
    from .consumable_state_attribute import ConsumableStateAttribute
    from .consumable_state_attribute_remaining import ConsumableStateAttributeRemaining
    from .consumable_state_attribute_remaining_unit import ConsumableStateAttributeRemainingUnit
    from .coordinate_dto import CoordinateDto
    from .line_map_entity import LineMapEntity
    from .line_map_entity_type import LineMapEntityType
    from .map_entity import MapEntity
    from .map_layer import MapLayer
    from .map_layer_dimensions import MapLayerDimensions
    from .map_layer_dimensions_x import MapLayerDimensionsX
    from .map_layer_dimensions_y import MapLayerDimensionsY
    from .map_layer_type import MapLayerType
    from .mqtt_config_dto import MqttConfigDto
    from .mqtt_config_dto_connection import MqttConfigDtoConnection
    from .mqtt_config_dto_connection_authentication import MqttConfigDtoConnectionAuthentication
    from .mqtt_config_dto_connection_authentication_client_certificate import (
        MqttConfigDtoConnectionAuthenticationClientCertificate,
    )
    from .mqtt_config_dto_connection_authentication_credentials import MqttConfigDtoConnectionAuthenticationCredentials
    from .mqtt_config_dto_connection_tls import MqttConfigDtoConnectionTls
    from .mqtt_config_dto_customizations import MqttConfigDtoCustomizations
    from .mqtt_config_dto_identity import MqttConfigDtoIdentity
    from .mqtt_config_dto_interfaces import MqttConfigDtoInterfaces
    from .mqtt_config_dto_interfaces_homeassistant import MqttConfigDtoInterfacesHomeassistant
    from .mqtt_config_dto_interfaces_homie import MqttConfigDtoInterfacesHomie
    from .mqtt_config_dto_optional_exposed_capabilities_item import MqttConfigDtoOptionalExposedCapabilitiesItem
    from .network_advertisement_config_dto import NetworkAdvertisementConfigDto
    from .ntp_client_config_dto import NtpClientConfigDto
    from .path_map_entity import PathMapEntity
    from .path_map_entity_type import PathMapEntityType
    from .point_map_entity import PointMapEntity
    from .point_map_entity_type import PointMapEntityType
    from .polygon_map_entity import PolygonMapEntity
    from .polygon_map_entity_type import PolygonMapEntityType
    from .preset_selection_state_attribute import PresetSelectionStateAttribute
    from .preset_selection_state_attribute_type import PresetSelectionStateAttributeType
    from .preset_selection_state_attribute_value import PresetSelectionStateAttributeValue
    from .schedule_time_dto import ScheduleTimeDto
    from .serializable_entity import SerializableEntity
    from .state_attribute import StateAttribute
    from .updater_config_dto import UpdaterConfigDto
    from .updater_config_dto_update_provider import UpdaterConfigDtoUpdateProvider
    from .updater_config_dto_update_provider_type import UpdaterConfigDtoUpdateProviderType
    from .valetudo_customizations_dto import ValetudoCustomizationsDto
    from .valetudo_data_point import ValetudoDataPoint
    from .valetudo_data_point_type import ValetudoDataPointType
    from .valetudo_dnd_configuration import ValetudoDndConfiguration
    from .valetudo_dnd_configuration_end import ValetudoDndConfigurationEnd
    from .valetudo_dnd_configuration_start import ValetudoDndConfigurationStart
    from .valetudo_go_to_location import ValetudoGoToLocation
    from .valetudo_go_to_location_coordinates import ValetudoGoToLocationCoordinates
    from .valetudo_manual_control_movement_command_type import ValetudoManualControlMovementCommandType
    from .valetudo_map import ValetudoMap
    from .valetudo_map_entities_item import ValetudoMapEntitiesItem
    from .valetudo_map_entities_item_one import ValetudoMapEntitiesItemOne
    from .valetudo_map_entities_item_one_type import ValetudoMapEntitiesItemOneType
    from .valetudo_map_entities_item_three import ValetudoMapEntitiesItemThree
    from .valetudo_map_entities_item_three_type import ValetudoMapEntitiesItemThreeType
    from .valetudo_map_entities_item_two import ValetudoMapEntitiesItemTwo
    from .valetudo_map_entities_item_two_type import ValetudoMapEntitiesItemTwoType
    from .valetudo_map_entities_item_zero import ValetudoMapEntitiesItemZero
    from .valetudo_map_entities_item_zero_type import ValetudoMapEntitiesItemZeroType
    from .valetudo_map_layers_item import ValetudoMapLayersItem
    from .valetudo_map_layers_item_dimensions import ValetudoMapLayersItemDimensions
    from .valetudo_map_layers_item_dimensions_x import ValetudoMapLayersItemDimensionsX
    from .valetudo_map_layers_item_dimensions_y import ValetudoMapLayersItemDimensionsY
    from .valetudo_map_layers_item_type import ValetudoMapLayersItemType
    from .valetudo_map_meta_data import ValetudoMapMetaData
    from .valetudo_map_segment import ValetudoMapSegment
    from .valetudo_map_size import ValetudoMapSize
    from .valetudo_map_snapshot import ValetudoMapSnapshot
    from .valetudo_map_snapshot_map import ValetudoMapSnapshotMap
    from .valetudo_map_snapshot_map_entities_item import ValetudoMapSnapshotMapEntitiesItem
    from .valetudo_map_snapshot_map_entities_item_one import ValetudoMapSnapshotMapEntitiesItemOne
    from .valetudo_map_snapshot_map_entities_item_one_type import ValetudoMapSnapshotMapEntitiesItemOneType
    from .valetudo_map_snapshot_map_entities_item_three import ValetudoMapSnapshotMapEntitiesItemThree
    from .valetudo_map_snapshot_map_entities_item_three_type import ValetudoMapSnapshotMapEntitiesItemThreeType
    from .valetudo_map_snapshot_map_entities_item_two import ValetudoMapSnapshotMapEntitiesItemTwo
    from .valetudo_map_snapshot_map_entities_item_two_type import ValetudoMapSnapshotMapEntitiesItemTwoType
    from .valetudo_map_snapshot_map_entities_item_zero import ValetudoMapSnapshotMapEntitiesItemZero
    from .valetudo_map_snapshot_map_entities_item_zero_type import ValetudoMapSnapshotMapEntitiesItemZeroType
    from .valetudo_map_snapshot_map_layers_item import ValetudoMapSnapshotMapLayersItem
    from .valetudo_map_snapshot_map_layers_item_dimensions import ValetudoMapSnapshotMapLayersItemDimensions
    from .valetudo_map_snapshot_map_layers_item_dimensions_x import ValetudoMapSnapshotMapLayersItemDimensionsX
    from .valetudo_map_snapshot_map_layers_item_dimensions_y import ValetudoMapSnapshotMapLayersItemDimensionsY
    from .valetudo_map_snapshot_map_layers_item_type import ValetudoMapSnapshotMapLayersItemType
    from .valetudo_map_snapshot_map_meta_data import ValetudoMapSnapshotMapMetaData
    from .valetudo_map_snapshot_map_size import ValetudoMapSnapshotMapSize
    from .valetudo_ntp_client_disabled_state import ValetudoNtpClientDisabledState
    from .valetudo_ntp_client_enabled_state import ValetudoNtpClientEnabledState
    from .valetudo_ntp_client_error_state import ValetudoNtpClientErrorState
    from .valetudo_ntp_client_error_state_type import ValetudoNtpClientErrorStateType
    from .valetudo_ntp_client_state import ValetudoNtpClientState
    from .valetudo_ntp_client_synced_state import ValetudoNtpClientSyncedState
    from .valetudo_restricted_zone import ValetudoRestrictedZone
    from .valetudo_restricted_zone_points import ValetudoRestrictedZonePoints
    from .valetudo_restricted_zone_points_pa import ValetudoRestrictedZonePointsPa
    from .valetudo_restricted_zone_points_pb import ValetudoRestrictedZonePointsPb
    from .valetudo_restricted_zone_points_pc import ValetudoRestrictedZonePointsPc
    from .valetudo_restricted_zone_points_pd import ValetudoRestrictedZonePointsPd
    from .valetudo_restricted_zone_type import ValetudoRestrictedZoneType
    from .valetudo_timer import ValetudoTimer
    from .valetudo_timer_action import ValetudoTimerAction
    from .valetudo_timer_action_params import ValetudoTimerActionParams
    from .valetudo_timer_action_type import ValetudoTimerActionType
    from .valetudo_timer_pre_actions_item import ValetudoTimerPreActionsItem
    from .valetudo_timer_pre_actions_item_params import ValetudoTimerPreActionsItemParams
    from .valetudo_timer_pre_actions_item_type import ValetudoTimerPreActionsItemType
    from .valetudo_updater_apply_pending_state import ValetudoUpdaterApplyPendingState
    from .valetudo_updater_approval_pending_state import ValetudoUpdaterApprovalPendingState
    from .valetudo_updater_disabled_state import ValetudoUpdaterDisabledState
    from .valetudo_updater_downloading_state import ValetudoUpdaterDownloadingState
    from .valetudo_updater_error_state import ValetudoUpdaterErrorState
    from .valetudo_updater_error_state_type import ValetudoUpdaterErrorStateType
    from .valetudo_updater_idle_state import ValetudoUpdaterIdleState
    from .valetudo_updater_no_update_required_state import ValetudoUpdaterNoUpdateRequiredState
    from .valetudo_updater_state import ValetudoUpdaterState
    from .valetudo_virtual_restrictions import ValetudoVirtualRestrictions
    from .valetudo_virtual_restrictions_restricted_zones_item import ValetudoVirtualRestrictionsRestrictedZonesItem
    from .valetudo_virtual_restrictions_restricted_zones_item_points import (
        ValetudoVirtualRestrictionsRestrictedZonesItemPoints,
    )
    from .valetudo_virtual_restrictions_restricted_zones_item_points_pa import (
        ValetudoVirtualRestrictionsRestrictedZonesItemPointsPa,
    )
    from .valetudo_virtual_restrictions_restricted_zones_item_points_pb import (
        ValetudoVirtualRestrictionsRestrictedZonesItemPointsPb,
    )
    from .valetudo_virtual_restrictions_restricted_zones_item_points_pc import (
        ValetudoVirtualRestrictionsRestrictedZonesItemPointsPc,
    )
    from .valetudo_virtual_restrictions_restricted_zones_item_points_pd import (
        ValetudoVirtualRestrictionsRestrictedZonesItemPointsPd,
    )
    from .valetudo_virtual_restrictions_restricted_zones_item_type import (
        ValetudoVirtualRestrictionsRestrictedZonesItemType,
    )
    from .valetudo_virtual_restrictions_virtual_walls_item import ValetudoVirtualRestrictionsVirtualWallsItem
    from .valetudo_virtual_restrictions_virtual_walls_item_points import (
        ValetudoVirtualRestrictionsVirtualWallsItemPoints,
    )
    from .valetudo_virtual_restrictions_virtual_walls_item_points_pa import (
        ValetudoVirtualRestrictionsVirtualWallsItemPointsPa,
    )
    from .valetudo_virtual_restrictions_virtual_walls_item_points_pb import (
        ValetudoVirtualRestrictionsVirtualWallsItemPointsPb,
    )
    from .valetudo_virtual_wall import ValetudoVirtualWall
    from .valetudo_virtual_wall_points import ValetudoVirtualWallPoints
    from .valetudo_virtual_wall_points_pa import ValetudoVirtualWallPointsPa
    from .valetudo_virtual_wall_points_pb import ValetudoVirtualWallPointsPb
    from .valetudo_voice_pack_operation_status import ValetudoVoicePackOperationStatus
    from .valetudo_voice_pack_operation_status_type import ValetudoVoicePackOperationStatusType
    from .valetudo_wifi_configuration import ValetudoWifiConfiguration
    from .valetudo_wifi_configuration_credentials import ValetudoWifiConfigurationCredentials
    from .valetudo_wifi_network import ValetudoWifiNetwork
    from .valetudo_wifi_network_details import ValetudoWifiNetworkDetails
    from .valetudo_wifi_status import ValetudoWifiStatus
    from .valetudo_wifi_status_details import ValetudoWifiStatusDetails
    from .valetudo_wifi_status_details_frequency import ValetudoWifiStatusDetailsFrequency
    from .valetudo_wifi_status_state import ValetudoWifiStatusState
    from .valetudo_zone import ValetudoZone
    from .valetudo_zone_points import ValetudoZonePoints
    from .valetudo_zone_points_pa import ValetudoZonePointsPa
    from .valetudo_zone_points_pb import ValetudoZonePointsPb
    from .valetudo_zone_points_pc import ValetudoZonePointsPc
    from .valetudo_zone_points_pd import ValetudoZonePointsPd
_dynamic_imports: typing.Dict[str, str] = {
    "AttachmentStateAttribute": ".attachment_state_attribute",
    "AttachmentStateAttributeType": ".attachment_state_attribute_type",
    "Attribute": ".attribute",
    "BasicAuthConfigDto": ".basic_auth_config_dto",
    "BatteryStateAttribute": ".battery_state_attribute",
    "BatteryStateAttributeFlag": ".battery_state_attribute_flag",
    "Configuration": ".configuration",
    "ConfigurationLogLevel": ".configuration_log_level",
    "ConfigurationMqtt": ".configuration_mqtt",
    "ConfigurationMqttConnection": ".configuration_mqtt_connection",
    "ConfigurationMqttConnectionAuthentication": ".configuration_mqtt_connection_authentication",
    "ConfigurationMqttConnectionAuthenticationClientCertificate": ".configuration_mqtt_connection_authentication_client_certificate",
    "ConfigurationMqttConnectionAuthenticationCredentials": ".configuration_mqtt_connection_authentication_credentials",
    "ConfigurationMqttConnectionTls": ".configuration_mqtt_connection_tls",
    "ConfigurationMqttCustomizations": ".configuration_mqtt_customizations",
    "ConfigurationMqttIdentity": ".configuration_mqtt_identity",
    "ConfigurationMqttInterfaces": ".configuration_mqtt_interfaces",
    "ConfigurationMqttInterfacesHomeassistant": ".configuration_mqtt_interfaces_homeassistant",
    "ConfigurationMqttInterfacesHomie": ".configuration_mqtt_interfaces_homie",
    "ConfigurationMqttOptionalExposedCapabilitiesItem": ".configuration_mqtt_optional_exposed_capabilities_item",
    "ConfigurationNetworkAdvertisement": ".configuration_network_advertisement",
    "ConfigurationNtpClient": ".configuration_ntp_client",
    "ConfigurationOobe": ".configuration_oobe",
    "ConfigurationRobot": ".configuration_robot",
    "ConfigurationUpdater": ".configuration_updater",
    "ConfigurationUpdaterUpdateProvider": ".configuration_updater_update_provider",
    "ConfigurationUpdaterUpdateProviderType": ".configuration_updater_update_provider_type",
    "ConfigurationValetudo": ".configuration_valetudo",
    "ConfigurationValetudoCustomizations": ".configuration_valetudo_customizations",
    "ConfigurationWebserver": ".configuration_webserver",
    "ConfigurationWebserverBasicAuth": ".configuration_webserver_basic_auth",
    "ConsumableStateAttribute": ".consumable_state_attribute",
    "ConsumableStateAttributeRemaining": ".consumable_state_attribute_remaining",
    "ConsumableStateAttributeRemainingUnit": ".consumable_state_attribute_remaining_unit",
    "CoordinateDto": ".coordinate_dto",
    "LineMapEntity": ".line_map_entity",
    "LineMapEntityType": ".line_map_entity_type",
    "MapEntity": ".map_entity",
    "MapLayer": ".map_layer",
    "MapLayerDimensions": ".map_layer_dimensions",
    "MapLayerDimensionsX": ".map_layer_dimensions_x",
    "MapLayerDimensionsY": ".map_layer_dimensions_y",
    "MapLayerType": ".map_layer_type",
    "MqttConfigDto": ".mqtt_config_dto",
    "MqttConfigDtoConnection": ".mqtt_config_dto_connection",
    "MqttConfigDtoConnectionAuthentication": ".mqtt_config_dto_connection_authentication",
    "MqttConfigDtoConnectionAuthenticationClientCertificate": ".mqtt_config_dto_connection_authentication_client_certificate",
    "MqttConfigDtoConnectionAuthenticationCredentials": ".mqtt_config_dto_connection_authentication_credentials",
    "MqttConfigDtoConnectionTls": ".mqtt_config_dto_connection_tls",
    "MqttConfigDtoCustomizations": ".mqtt_config_dto_customizations",
    "MqttConfigDtoIdentity": ".mqtt_config_dto_identity",
    "MqttConfigDtoInterfaces": ".mqtt_config_dto_interfaces",
    "MqttConfigDtoInterfacesHomeassistant": ".mqtt_config_dto_interfaces_homeassistant",
    "MqttConfigDtoInterfacesHomie": ".mqtt_config_dto_interfaces_homie",
    "MqttConfigDtoOptionalExposedCapabilitiesItem": ".mqtt_config_dto_optional_exposed_capabilities_item",
    "NetworkAdvertisementConfigDto": ".network_advertisement_config_dto",
    "NtpClientConfigDto": ".ntp_client_config_dto",
    "PathMapEntity": ".path_map_entity",
    "PathMapEntityType": ".path_map_entity_type",
    "PointMapEntity": ".point_map_entity",
    "PointMapEntityType": ".point_map_entity_type",
    "PolygonMapEntity": ".polygon_map_entity",
    "PolygonMapEntityType": ".polygon_map_entity_type",
    "PresetSelectionStateAttribute": ".preset_selection_state_attribute",
    "PresetSelectionStateAttributeType": ".preset_selection_state_attribute_type",
    "PresetSelectionStateAttributeValue": ".preset_selection_state_attribute_value",
    "ScheduleTimeDto": ".schedule_time_dto",
    "SerializableEntity": ".serializable_entity",
    "StateAttribute": ".state_attribute",
    "UpdaterConfigDto": ".updater_config_dto",
    "UpdaterConfigDtoUpdateProvider": ".updater_config_dto_update_provider",
    "UpdaterConfigDtoUpdateProviderType": ".updater_config_dto_update_provider_type",
    "ValetudoCustomizationsDto": ".valetudo_customizations_dto",
    "ValetudoDataPoint": ".valetudo_data_point",
    "ValetudoDataPointType": ".valetudo_data_point_type",
    "ValetudoDndConfiguration": ".valetudo_dnd_configuration",
    "ValetudoDndConfigurationEnd": ".valetudo_dnd_configuration_end",
    "ValetudoDndConfigurationStart": ".valetudo_dnd_configuration_start",
    "ValetudoGoToLocation": ".valetudo_go_to_location",
    "ValetudoGoToLocationCoordinates": ".valetudo_go_to_location_coordinates",
    "ValetudoManualControlMovementCommandType": ".valetudo_manual_control_movement_command_type",
    "ValetudoMap": ".valetudo_map",
    "ValetudoMapEntitiesItem": ".valetudo_map_entities_item",
    "ValetudoMapEntitiesItemOne": ".valetudo_map_entities_item_one",
    "ValetudoMapEntitiesItemOneType": ".valetudo_map_entities_item_one_type",
    "ValetudoMapEntitiesItemThree": ".valetudo_map_entities_item_three",
    "ValetudoMapEntitiesItemThreeType": ".valetudo_map_entities_item_three_type",
    "ValetudoMapEntitiesItemTwo": ".valetudo_map_entities_item_two",
    "ValetudoMapEntitiesItemTwoType": ".valetudo_map_entities_item_two_type",
    "ValetudoMapEntitiesItemZero": ".valetudo_map_entities_item_zero",
    "ValetudoMapEntitiesItemZeroType": ".valetudo_map_entities_item_zero_type",
    "ValetudoMapLayersItem": ".valetudo_map_layers_item",
    "ValetudoMapLayersItemDimensions": ".valetudo_map_layers_item_dimensions",
    "ValetudoMapLayersItemDimensionsX": ".valetudo_map_layers_item_dimensions_x",
    "ValetudoMapLayersItemDimensionsY": ".valetudo_map_layers_item_dimensions_y",
    "ValetudoMapLayersItemType": ".valetudo_map_layers_item_type",
    "ValetudoMapMetaData": ".valetudo_map_meta_data",
    "ValetudoMapSegment": ".valetudo_map_segment",
    "ValetudoMapSize": ".valetudo_map_size",
    "ValetudoMapSnapshot": ".valetudo_map_snapshot",
    "ValetudoMapSnapshotMap": ".valetudo_map_snapshot_map",
    "ValetudoMapSnapshotMapEntitiesItem": ".valetudo_map_snapshot_map_entities_item",
    "ValetudoMapSnapshotMapEntitiesItemOne": ".valetudo_map_snapshot_map_entities_item_one",
    "ValetudoMapSnapshotMapEntitiesItemOneType": ".valetudo_map_snapshot_map_entities_item_one_type",
    "ValetudoMapSnapshotMapEntitiesItemThree": ".valetudo_map_snapshot_map_entities_item_three",
    "ValetudoMapSnapshotMapEntitiesItemThreeType": ".valetudo_map_snapshot_map_entities_item_three_type",
    "ValetudoMapSnapshotMapEntitiesItemTwo": ".valetudo_map_snapshot_map_entities_item_two",
    "ValetudoMapSnapshotMapEntitiesItemTwoType": ".valetudo_map_snapshot_map_entities_item_two_type",
    "ValetudoMapSnapshotMapEntitiesItemZero": ".valetudo_map_snapshot_map_entities_item_zero",
    "ValetudoMapSnapshotMapEntitiesItemZeroType": ".valetudo_map_snapshot_map_entities_item_zero_type",
    "ValetudoMapSnapshotMapLayersItem": ".valetudo_map_snapshot_map_layers_item",
    "ValetudoMapSnapshotMapLayersItemDimensions": ".valetudo_map_snapshot_map_layers_item_dimensions",
    "ValetudoMapSnapshotMapLayersItemDimensionsX": ".valetudo_map_snapshot_map_layers_item_dimensions_x",
    "ValetudoMapSnapshotMapLayersItemDimensionsY": ".valetudo_map_snapshot_map_layers_item_dimensions_y",
    "ValetudoMapSnapshotMapLayersItemType": ".valetudo_map_snapshot_map_layers_item_type",
    "ValetudoMapSnapshotMapMetaData": ".valetudo_map_snapshot_map_meta_data",
    "ValetudoMapSnapshotMapSize": ".valetudo_map_snapshot_map_size",
    "ValetudoNtpClientDisabledState": ".valetudo_ntp_client_disabled_state",
    "ValetudoNtpClientEnabledState": ".valetudo_ntp_client_enabled_state",
    "ValetudoNtpClientErrorState": ".valetudo_ntp_client_error_state",
    "ValetudoNtpClientErrorStateType": ".valetudo_ntp_client_error_state_type",
    "ValetudoNtpClientState": ".valetudo_ntp_client_state",
    "ValetudoNtpClientSyncedState": ".valetudo_ntp_client_synced_state",
    "ValetudoRestrictedZone": ".valetudo_restricted_zone",
    "ValetudoRestrictedZonePoints": ".valetudo_restricted_zone_points",
    "ValetudoRestrictedZonePointsPa": ".valetudo_restricted_zone_points_pa",
    "ValetudoRestrictedZonePointsPb": ".valetudo_restricted_zone_points_pb",
    "ValetudoRestrictedZonePointsPc": ".valetudo_restricted_zone_points_pc",
    "ValetudoRestrictedZonePointsPd": ".valetudo_restricted_zone_points_pd",
    "ValetudoRestrictedZoneType": ".valetudo_restricted_zone_type",
    "ValetudoTimer": ".valetudo_timer",
    "ValetudoTimerAction": ".valetudo_timer_action",
    "ValetudoTimerActionParams": ".valetudo_timer_action_params",
    "ValetudoTimerActionType": ".valetudo_timer_action_type",
    "ValetudoTimerPreActionsItem": ".valetudo_timer_pre_actions_item",
    "ValetudoTimerPreActionsItemParams": ".valetudo_timer_pre_actions_item_params",
    "ValetudoTimerPreActionsItemType": ".valetudo_timer_pre_actions_item_type",
    "ValetudoUpdaterApplyPendingState": ".valetudo_updater_apply_pending_state",
    "ValetudoUpdaterApprovalPendingState": ".valetudo_updater_approval_pending_state",
    "ValetudoUpdaterDisabledState": ".valetudo_updater_disabled_state",
    "ValetudoUpdaterDownloadingState": ".valetudo_updater_downloading_state",
    "ValetudoUpdaterErrorState": ".valetudo_updater_error_state",
    "ValetudoUpdaterErrorStateType": ".valetudo_updater_error_state_type",
    "ValetudoUpdaterIdleState": ".valetudo_updater_idle_state",
    "ValetudoUpdaterNoUpdateRequiredState": ".valetudo_updater_no_update_required_state",
    "ValetudoUpdaterState": ".valetudo_updater_state",
    "ValetudoVirtualRestrictions": ".valetudo_virtual_restrictions",
    "ValetudoVirtualRestrictionsRestrictedZonesItem": ".valetudo_virtual_restrictions_restricted_zones_item",
    "ValetudoVirtualRestrictionsRestrictedZonesItemPoints": ".valetudo_virtual_restrictions_restricted_zones_item_points",
    "ValetudoVirtualRestrictionsRestrictedZonesItemPointsPa": ".valetudo_virtual_restrictions_restricted_zones_item_points_pa",
    "ValetudoVirtualRestrictionsRestrictedZonesItemPointsPb": ".valetudo_virtual_restrictions_restricted_zones_item_points_pb",
    "ValetudoVirtualRestrictionsRestrictedZonesItemPointsPc": ".valetudo_virtual_restrictions_restricted_zones_item_points_pc",
    "ValetudoVirtualRestrictionsRestrictedZonesItemPointsPd": ".valetudo_virtual_restrictions_restricted_zones_item_points_pd",
    "ValetudoVirtualRestrictionsRestrictedZonesItemType": ".valetudo_virtual_restrictions_restricted_zones_item_type",
    "ValetudoVirtualRestrictionsVirtualWallsItem": ".valetudo_virtual_restrictions_virtual_walls_item",
    "ValetudoVirtualRestrictionsVirtualWallsItemPoints": ".valetudo_virtual_restrictions_virtual_walls_item_points",
    "ValetudoVirtualRestrictionsVirtualWallsItemPointsPa": ".valetudo_virtual_restrictions_virtual_walls_item_points_pa",
    "ValetudoVirtualRestrictionsVirtualWallsItemPointsPb": ".valetudo_virtual_restrictions_virtual_walls_item_points_pb",
    "ValetudoVirtualWall": ".valetudo_virtual_wall",
    "ValetudoVirtualWallPoints": ".valetudo_virtual_wall_points",
    "ValetudoVirtualWallPointsPa": ".valetudo_virtual_wall_points_pa",
    "ValetudoVirtualWallPointsPb": ".valetudo_virtual_wall_points_pb",
    "ValetudoVoicePackOperationStatus": ".valetudo_voice_pack_operation_status",
    "ValetudoVoicePackOperationStatusType": ".valetudo_voice_pack_operation_status_type",
    "ValetudoWifiConfiguration": ".valetudo_wifi_configuration",
    "ValetudoWifiConfigurationCredentials": ".valetudo_wifi_configuration_credentials",
    "ValetudoWifiNetwork": ".valetudo_wifi_network",
    "ValetudoWifiNetworkDetails": ".valetudo_wifi_network_details",
    "ValetudoWifiStatus": ".valetudo_wifi_status",
    "ValetudoWifiStatusDetails": ".valetudo_wifi_status_details",
    "ValetudoWifiStatusDetailsFrequency": ".valetudo_wifi_status_details_frequency",
    "ValetudoWifiStatusState": ".valetudo_wifi_status_state",
    "ValetudoZone": ".valetudo_zone",
    "ValetudoZonePoints": ".valetudo_zone_points",
    "ValetudoZonePointsPa": ".valetudo_zone_points_pa",
    "ValetudoZonePointsPb": ".valetudo_zone_points_pb",
    "ValetudoZonePointsPc": ".valetudo_zone_points_pc",
    "ValetudoZonePointsPd": ".valetudo_zone_points_pd",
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
    "AttachmentStateAttribute",
    "AttachmentStateAttributeType",
    "Attribute",
    "BasicAuthConfigDto",
    "BatteryStateAttribute",
    "BatteryStateAttributeFlag",
    "Configuration",
    "ConfigurationLogLevel",
    "ConfigurationMqtt",
    "ConfigurationMqttConnection",
    "ConfigurationMqttConnectionAuthentication",
    "ConfigurationMqttConnectionAuthenticationClientCertificate",
    "ConfigurationMqttConnectionAuthenticationCredentials",
    "ConfigurationMqttConnectionTls",
    "ConfigurationMqttCustomizations",
    "ConfigurationMqttIdentity",
    "ConfigurationMqttInterfaces",
    "ConfigurationMqttInterfacesHomeassistant",
    "ConfigurationMqttInterfacesHomie",
    "ConfigurationMqttOptionalExposedCapabilitiesItem",
    "ConfigurationNetworkAdvertisement",
    "ConfigurationNtpClient",
    "ConfigurationOobe",
    "ConfigurationRobot",
    "ConfigurationUpdater",
    "ConfigurationUpdaterUpdateProvider",
    "ConfigurationUpdaterUpdateProviderType",
    "ConfigurationValetudo",
    "ConfigurationValetudoCustomizations",
    "ConfigurationWebserver",
    "ConfigurationWebserverBasicAuth",
    "ConsumableStateAttribute",
    "ConsumableStateAttributeRemaining",
    "ConsumableStateAttributeRemainingUnit",
    "CoordinateDto",
    "LineMapEntity",
    "LineMapEntityType",
    "MapEntity",
    "MapLayer",
    "MapLayerDimensions",
    "MapLayerDimensionsX",
    "MapLayerDimensionsY",
    "MapLayerType",
    "MqttConfigDto",
    "MqttConfigDtoConnection",
    "MqttConfigDtoConnectionAuthentication",
    "MqttConfigDtoConnectionAuthenticationClientCertificate",
    "MqttConfigDtoConnectionAuthenticationCredentials",
    "MqttConfigDtoConnectionTls",
    "MqttConfigDtoCustomizations",
    "MqttConfigDtoIdentity",
    "MqttConfigDtoInterfaces",
    "MqttConfigDtoInterfacesHomeassistant",
    "MqttConfigDtoInterfacesHomie",
    "MqttConfigDtoOptionalExposedCapabilitiesItem",
    "NetworkAdvertisementConfigDto",
    "NtpClientConfigDto",
    "PathMapEntity",
    "PathMapEntityType",
    "PointMapEntity",
    "PointMapEntityType",
    "PolygonMapEntity",
    "PolygonMapEntityType",
    "PresetSelectionStateAttribute",
    "PresetSelectionStateAttributeType",
    "PresetSelectionStateAttributeValue",
    "ScheduleTimeDto",
    "SerializableEntity",
    "StateAttribute",
    "UpdaterConfigDto",
    "UpdaterConfigDtoUpdateProvider",
    "UpdaterConfigDtoUpdateProviderType",
    "ValetudoCustomizationsDto",
    "ValetudoDataPoint",
    "ValetudoDataPointType",
    "ValetudoDndConfiguration",
    "ValetudoDndConfigurationEnd",
    "ValetudoDndConfigurationStart",
    "ValetudoGoToLocation",
    "ValetudoGoToLocationCoordinates",
    "ValetudoManualControlMovementCommandType",
    "ValetudoMap",
    "ValetudoMapEntitiesItem",
    "ValetudoMapEntitiesItemOne",
    "ValetudoMapEntitiesItemOneType",
    "ValetudoMapEntitiesItemThree",
    "ValetudoMapEntitiesItemThreeType",
    "ValetudoMapEntitiesItemTwo",
    "ValetudoMapEntitiesItemTwoType",
    "ValetudoMapEntitiesItemZero",
    "ValetudoMapEntitiesItemZeroType",
    "ValetudoMapLayersItem",
    "ValetudoMapLayersItemDimensions",
    "ValetudoMapLayersItemDimensionsX",
    "ValetudoMapLayersItemDimensionsY",
    "ValetudoMapLayersItemType",
    "ValetudoMapMetaData",
    "ValetudoMapSegment",
    "ValetudoMapSize",
    "ValetudoMapSnapshot",
    "ValetudoMapSnapshotMap",
    "ValetudoMapSnapshotMapEntitiesItem",
    "ValetudoMapSnapshotMapEntitiesItemOne",
    "ValetudoMapSnapshotMapEntitiesItemOneType",
    "ValetudoMapSnapshotMapEntitiesItemThree",
    "ValetudoMapSnapshotMapEntitiesItemThreeType",
    "ValetudoMapSnapshotMapEntitiesItemTwo",
    "ValetudoMapSnapshotMapEntitiesItemTwoType",
    "ValetudoMapSnapshotMapEntitiesItemZero",
    "ValetudoMapSnapshotMapEntitiesItemZeroType",
    "ValetudoMapSnapshotMapLayersItem",
    "ValetudoMapSnapshotMapLayersItemDimensions",
    "ValetudoMapSnapshotMapLayersItemDimensionsX",
    "ValetudoMapSnapshotMapLayersItemDimensionsY",
    "ValetudoMapSnapshotMapLayersItemType",
    "ValetudoMapSnapshotMapMetaData",
    "ValetudoMapSnapshotMapSize",
    "ValetudoNtpClientDisabledState",
    "ValetudoNtpClientEnabledState",
    "ValetudoNtpClientErrorState",
    "ValetudoNtpClientErrorStateType",
    "ValetudoNtpClientState",
    "ValetudoNtpClientSyncedState",
    "ValetudoRestrictedZone",
    "ValetudoRestrictedZonePoints",
    "ValetudoRestrictedZonePointsPa",
    "ValetudoRestrictedZonePointsPb",
    "ValetudoRestrictedZonePointsPc",
    "ValetudoRestrictedZonePointsPd",
    "ValetudoRestrictedZoneType",
    "ValetudoTimer",
    "ValetudoTimerAction",
    "ValetudoTimerActionParams",
    "ValetudoTimerActionType",
    "ValetudoTimerPreActionsItem",
    "ValetudoTimerPreActionsItemParams",
    "ValetudoTimerPreActionsItemType",
    "ValetudoUpdaterApplyPendingState",
    "ValetudoUpdaterApprovalPendingState",
    "ValetudoUpdaterDisabledState",
    "ValetudoUpdaterDownloadingState",
    "ValetudoUpdaterErrorState",
    "ValetudoUpdaterErrorStateType",
    "ValetudoUpdaterIdleState",
    "ValetudoUpdaterNoUpdateRequiredState",
    "ValetudoUpdaterState",
    "ValetudoVirtualRestrictions",
    "ValetudoVirtualRestrictionsRestrictedZonesItem",
    "ValetudoVirtualRestrictionsRestrictedZonesItemPoints",
    "ValetudoVirtualRestrictionsRestrictedZonesItemPointsPa",
    "ValetudoVirtualRestrictionsRestrictedZonesItemPointsPb",
    "ValetudoVirtualRestrictionsRestrictedZonesItemPointsPc",
    "ValetudoVirtualRestrictionsRestrictedZonesItemPointsPd",
    "ValetudoVirtualRestrictionsRestrictedZonesItemType",
    "ValetudoVirtualRestrictionsVirtualWallsItem",
    "ValetudoVirtualRestrictionsVirtualWallsItemPoints",
    "ValetudoVirtualRestrictionsVirtualWallsItemPointsPa",
    "ValetudoVirtualRestrictionsVirtualWallsItemPointsPb",
    "ValetudoVirtualWall",
    "ValetudoVirtualWallPoints",
    "ValetudoVirtualWallPointsPa",
    "ValetudoVirtualWallPointsPb",
    "ValetudoVoicePackOperationStatus",
    "ValetudoVoicePackOperationStatusType",
    "ValetudoWifiConfiguration",
    "ValetudoWifiConfigurationCredentials",
    "ValetudoWifiNetwork",
    "ValetudoWifiNetworkDetails",
    "ValetudoWifiStatus",
    "ValetudoWifiStatusDetails",
    "ValetudoWifiStatusDetailsFrequency",
    "ValetudoWifiStatusState",
    "ValetudoZone",
    "ValetudoZonePoints",
    "ValetudoZonePointsPa",
    "ValetudoZonePointsPb",
    "ValetudoZonePointsPc",
    "ValetudoZonePointsPd",
]
