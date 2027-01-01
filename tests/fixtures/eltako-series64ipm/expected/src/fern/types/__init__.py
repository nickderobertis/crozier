



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .actuator_service_device import ActuatorServiceDevice
    from .api_key_response import ApiKeyResponse
    from .api_object import ApiObject
    from .app_link_object import AppLinkObject
    from .app_object import AppObject
    from .automation_object import AutomationObject
    from .automation_response import AutomationResponse
    from .automation_status import AutomationStatus
    from .automation_status_errors_item import AutomationStatusErrorsItem
    from .binary_data import BinaryData
    from .category import Category
    from .central_down_button_dimmer_logic_configuration import CentralDownButtonDimmerLogicConfiguration
    from .central_up_button_dimmer_logic_configuration import CentralUpButtonDimmerLogicConfiguration
    from .certificate import Certificate
    from .channel import Channel
    from .channels import Channels
    from .characteristic import Characteristic
    from .characteristic_object import CharacteristicObject
    from .characteristic_value import CharacteristicValue
    from .configuration import Configuration
    from .configuration_add_ons_item import ConfigurationAddOnsItem
    from .configuration_logic_configuration import ConfigurationLogicConfiguration
    from .device_creation_info import DeviceCreationInfo
    from .device_guid import DeviceGuid
    from .device_info import DeviceInfo
    from .directional_down_button_dimmer_logic_configuration import DirectionalDownButtonDimmerLogicConfiguration
    from .directional_down_button_dimmer_logic_configuration_slumber_extension import (
        DirectionalDownButtonDimmerLogicConfigurationSlumberExtension,
    )
    from .directional_up_button_dimmer_logic_configuration import DirectionalUpButtonDimmerLogicConfiguration
    from .directional_up_button_dimmer_logic_configuration_children_room_extension import (
        DirectionalUpButtonDimmerLogicConfigurationChildrenRoomExtension,
    )
    from .directional_up_button_dimmer_logic_configuration_light_alarm_extension import (
        DirectionalUpButtonDimmerLogicConfigurationLightAlarmExtension,
    )
    from .display_name import DisplayName
    from .en_ocean_bridge_direction import EnOceanBridgeDirection
    from .en_ocean_configuration import EnOceanConfiguration
    from .en_ocean_configuration_repeater_level import EnOceanConfigurationRepeaterLevel
    from .en_ocean_configuration_repeater_mode import EnOceanConfigurationRepeaterMode
    from .en_ocean_eur_id import EnOceanEurId
    from .en_ocean_scan_result import EnOceanScanResult
    from .en_ocean_scan_result_item import EnOceanScanResultItem
    from .en_ocean_service_device import EnOceanServiceDevice
    from .en_ocean_status import EnOceanStatus
    from .en_ocean_status_health import EnOceanStatusHealth
    from .enum_object import EnumObject
    from .feature_object import FeatureObject
    from .firmware_update_response import FirmwareUpdateResponse
    from .identifier import Identifier
    from .identify_object import IdentifyObject
    from .infos_object import InfosObject
    from .manufacturer_object import ManufacturerObject
    from .matter_config import MatterConfig
    from .matter_configuration import MatterConfiguration
    from .matter_service import MatterService
    from .matter_service_device import MatterServiceDevice
    from .product_guid import ProductGuid
    from .product_name import ProductName
    from .product_object import ProductObject
    from .product_object_db import ProductObjectDb
    from .products import Products
    from .response_item import ResponseItem
    from .scene_button_dimmer_logic_configuration import SceneButtonDimmerLogicConfiguration
    from .scene_button_dimmer_logic_configuration_scene_value_override_extension import (
        SceneButtonDimmerLogicConfigurationSceneValueOverrideExtension,
    )
    from .serial_number import SerialNumber
    from .service_device import ServiceDevice
    from .service_device_creation_info import ServiceDeviceCreationInfo
    from .service_device_creation_info_device_guid import ServiceDeviceCreationInfoDeviceGuid
    from .service_device_creation_info_device_guid_one import ServiceDeviceCreationInfoDeviceGuidOne
    from .service_device_guid import ServiceDeviceGuid
    from .service_object import ServiceObject
    from .universal_button_dimmer_logic_configuration import UniversalButtonDimmerLogicConfiguration
    from .universal_button_dimmer_logic_configuration_children_room_extension import (
        UniversalButtonDimmerLogicConfigurationChildrenRoomExtension,
    )
    from .universal_button_dimmer_logic_configuration_slumber_extension import (
        UniversalButtonDimmerLogicConfigurationSlumberExtension,
    )
    from .update_auth_object import UpdateAuthObject
    from .update_data_object import UpdateDataObject
    from .update_version_object import UpdateVersionObject
    from .user_info import UserInfo
    from .uuid_ import Uuid
    from .version_object import VersionObject
    from .well_known import WellKnown
_dynamic_imports: typing.Dict[str, str] = {
    "ActuatorServiceDevice": ".actuator_service_device",
    "ApiKeyResponse": ".api_key_response",
    "ApiObject": ".api_object",
    "AppLinkObject": ".app_link_object",
    "AppObject": ".app_object",
    "AutomationObject": ".automation_object",
    "AutomationResponse": ".automation_response",
    "AutomationStatus": ".automation_status",
    "AutomationStatusErrorsItem": ".automation_status_errors_item",
    "BinaryData": ".binary_data",
    "Category": ".category",
    "CentralDownButtonDimmerLogicConfiguration": ".central_down_button_dimmer_logic_configuration",
    "CentralUpButtonDimmerLogicConfiguration": ".central_up_button_dimmer_logic_configuration",
    "Certificate": ".certificate",
    "Channel": ".channel",
    "Channels": ".channels",
    "Characteristic": ".characteristic",
    "CharacteristicObject": ".characteristic_object",
    "CharacteristicValue": ".characteristic_value",
    "Configuration": ".configuration",
    "ConfigurationAddOnsItem": ".configuration_add_ons_item",
    "ConfigurationLogicConfiguration": ".configuration_logic_configuration",
    "DeviceCreationInfo": ".device_creation_info",
    "DeviceGuid": ".device_guid",
    "DeviceInfo": ".device_info",
    "DirectionalDownButtonDimmerLogicConfiguration": ".directional_down_button_dimmer_logic_configuration",
    "DirectionalDownButtonDimmerLogicConfigurationSlumberExtension": ".directional_down_button_dimmer_logic_configuration_slumber_extension",
    "DirectionalUpButtonDimmerLogicConfiguration": ".directional_up_button_dimmer_logic_configuration",
    "DirectionalUpButtonDimmerLogicConfigurationChildrenRoomExtension": ".directional_up_button_dimmer_logic_configuration_children_room_extension",
    "DirectionalUpButtonDimmerLogicConfigurationLightAlarmExtension": ".directional_up_button_dimmer_logic_configuration_light_alarm_extension",
    "DisplayName": ".display_name",
    "EnOceanBridgeDirection": ".en_ocean_bridge_direction",
    "EnOceanConfiguration": ".en_ocean_configuration",
    "EnOceanConfigurationRepeaterLevel": ".en_ocean_configuration_repeater_level",
    "EnOceanConfigurationRepeaterMode": ".en_ocean_configuration_repeater_mode",
    "EnOceanEurId": ".en_ocean_eur_id",
    "EnOceanScanResult": ".en_ocean_scan_result",
    "EnOceanScanResultItem": ".en_ocean_scan_result_item",
    "EnOceanServiceDevice": ".en_ocean_service_device",
    "EnOceanStatus": ".en_ocean_status",
    "EnOceanStatusHealth": ".en_ocean_status_health",
    "EnumObject": ".enum_object",
    "FeatureObject": ".feature_object",
    "FirmwareUpdateResponse": ".firmware_update_response",
    "Identifier": ".identifier",
    "IdentifyObject": ".identify_object",
    "InfosObject": ".infos_object",
    "ManufacturerObject": ".manufacturer_object",
    "MatterConfig": ".matter_config",
    "MatterConfiguration": ".matter_configuration",
    "MatterService": ".matter_service",
    "MatterServiceDevice": ".matter_service_device",
    "ProductGuid": ".product_guid",
    "ProductName": ".product_name",
    "ProductObject": ".product_object",
    "ProductObjectDb": ".product_object_db",
    "Products": ".products",
    "ResponseItem": ".response_item",
    "SceneButtonDimmerLogicConfiguration": ".scene_button_dimmer_logic_configuration",
    "SceneButtonDimmerLogicConfigurationSceneValueOverrideExtension": ".scene_button_dimmer_logic_configuration_scene_value_override_extension",
    "SerialNumber": ".serial_number",
    "ServiceDevice": ".service_device",
    "ServiceDeviceCreationInfo": ".service_device_creation_info",
    "ServiceDeviceCreationInfoDeviceGuid": ".service_device_creation_info_device_guid",
    "ServiceDeviceCreationInfoDeviceGuidOne": ".service_device_creation_info_device_guid_one",
    "ServiceDeviceGuid": ".service_device_guid",
    "ServiceObject": ".service_object",
    "UniversalButtonDimmerLogicConfiguration": ".universal_button_dimmer_logic_configuration",
    "UniversalButtonDimmerLogicConfigurationChildrenRoomExtension": ".universal_button_dimmer_logic_configuration_children_room_extension",
    "UniversalButtonDimmerLogicConfigurationSlumberExtension": ".universal_button_dimmer_logic_configuration_slumber_extension",
    "UpdateAuthObject": ".update_auth_object",
    "UpdateDataObject": ".update_data_object",
    "UpdateVersionObject": ".update_version_object",
    "UserInfo": ".user_info",
    "Uuid": ".uuid_",
    "VersionObject": ".version_object",
    "WellKnown": ".well_known",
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
    "ActuatorServiceDevice",
    "ApiKeyResponse",
    "ApiObject",
    "AppLinkObject",
    "AppObject",
    "AutomationObject",
    "AutomationResponse",
    "AutomationStatus",
    "AutomationStatusErrorsItem",
    "BinaryData",
    "Category",
    "CentralDownButtonDimmerLogicConfiguration",
    "CentralUpButtonDimmerLogicConfiguration",
    "Certificate",
    "Channel",
    "Channels",
    "Characteristic",
    "CharacteristicObject",
    "CharacteristicValue",
    "Configuration",
    "ConfigurationAddOnsItem",
    "ConfigurationLogicConfiguration",
    "DeviceCreationInfo",
    "DeviceGuid",
    "DeviceInfo",
    "DirectionalDownButtonDimmerLogicConfiguration",
    "DirectionalDownButtonDimmerLogicConfigurationSlumberExtension",
    "DirectionalUpButtonDimmerLogicConfiguration",
    "DirectionalUpButtonDimmerLogicConfigurationChildrenRoomExtension",
    "DirectionalUpButtonDimmerLogicConfigurationLightAlarmExtension",
    "DisplayName",
    "EnOceanBridgeDirection",
    "EnOceanConfiguration",
    "EnOceanConfigurationRepeaterLevel",
    "EnOceanConfigurationRepeaterMode",
    "EnOceanEurId",
    "EnOceanScanResult",
    "EnOceanScanResultItem",
    "EnOceanServiceDevice",
    "EnOceanStatus",
    "EnOceanStatusHealth",
    "EnumObject",
    "FeatureObject",
    "FirmwareUpdateResponse",
    "Identifier",
    "IdentifyObject",
    "InfosObject",
    "ManufacturerObject",
    "MatterConfig",
    "MatterConfiguration",
    "MatterService",
    "MatterServiceDevice",
    "ProductGuid",
    "ProductName",
    "ProductObject",
    "ProductObjectDb",
    "Products",
    "ResponseItem",
    "SceneButtonDimmerLogicConfiguration",
    "SceneButtonDimmerLogicConfigurationSceneValueOverrideExtension",
    "SerialNumber",
    "ServiceDevice",
    "ServiceDeviceCreationInfo",
    "ServiceDeviceCreationInfoDeviceGuid",
    "ServiceDeviceCreationInfoDeviceGuidOne",
    "ServiceDeviceGuid",
    "ServiceObject",
    "UniversalButtonDimmerLogicConfiguration",
    "UniversalButtonDimmerLogicConfigurationChildrenRoomExtension",
    "UniversalButtonDimmerLogicConfigurationSlumberExtension",
    "UpdateAuthObject",
    "UpdateDataObject",
    "UpdateVersionObject",
    "UserInfo",
    "Uuid",
    "VersionObject",
    "WellKnown",
]
