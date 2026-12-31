



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .blob import Blob
    from .boot_count import BootCount
    from .code_hex import CodeHex
    from .config import Config
    from .config_request import ConfigRequest
    from .custom import Custom
    from .event import Event
    from .event_topic import EventTopic
    from .event_topic_action import EventTopicAction
    from .event_topic_argument import EventTopicArgument
    from .event_topic_resource_type import EventTopicResourceType
    from .geo_coords import GeoCoords
    from .geo_coords_read_only import GeoCoordsReadOnly
    from .id import Id
    from .id_read_only import IdReadOnly
    from .is_online import IsOnline
    from .item import Item
    from .item_list import ItemList
    from .item_protocol import ItemProtocol
    from .item_type import ItemType
    from .item_update import ItemUpdate
    from .key import Key
    from .key_value_pair import KeyValuePair
    from .key_value_pair_update import KeyValuePairUpdate
    from .label import Label
    from .list_of_item_ids import ListOfItemIds
    from .list_of_set_ids import ListOfSetIds
    from .location import Location
    from .location_request import LocationRequest
    from .location_rule import LocationRule
    from .location_rule_conditions import LocationRuleConditions
    from .location_rule_conditions_one import LocationRuleConditionsOne
    from .location_rule_conditions_one_to_location import LocationRuleConditionsOneToLocation
    from .location_rule_conditions_one_to_location_id import LocationRuleConditionsOneToLocationId
    from .location_rule_conditions_one_to_location_url import LocationRuleConditionsOneToLocationUrl
    from .location_rule_conditions_zero import LocationRuleConditionsZero
    from .location_rule_conditions_zero_from_location import LocationRuleConditionsZeroFromLocation
    from .location_rule_conditions_zero_from_location_id import LocationRuleConditionsZeroFromLocationId
    from .location_rule_conditions_zero_from_location_url import LocationRuleConditionsZeroFromLocationUrl
    from .location_rule_parameters import LocationRuleParameters
    from .location_rule_type import LocationRuleType
    from .location_rule_update import LocationRuleUpdate
    from .location_rule_update_conditions import LocationRuleUpdateConditions
    from .metadata import Metadata
    from .move_count import MoveCount
    from .name import Name
    from .presence import Presence
    from .proximity import Proximity
    from .request_counter import RequestCounter
    from .response_default_resource import ResponseDefaultResource
    from .response_default_resource_resource import ResponseDefaultResourceResource
    from .response_envelope import ResponseEnvelope
    from .response_list_resource import ResponseListResource
    from .restart_request import RestartRequest
    from .rule_enabled import RuleEnabled
    from .senses import Senses
    from .senses_request import SensesRequest
    from .serial_number import SerialNumber
    from .service import Service
    from .spot_base import SpotBase
    from .spot_base_antenna_report_locations_item import SpotBaseAntennaReportLocationsItem
    from .spot_get import SpotGet
    from .spot_list import SpotList
    from .spot_set import SpotSet
    from .spot_set_base import SpotSetBase
    from .spot_set_create import SpotSetCreate
    from .spot_set_create_operator import SpotSetCreateOperator
    from .spot_set_create_restrictions import SpotSetCreateRestrictions
    from .spot_set_create_type import SpotSetCreateType
    from .spot_set_create_value import SpotSetCreateValue
    from .spot_set_operator import SpotSetOperator
    from .spot_set_restrictions import SpotSetRestrictions
    from .spot_set_type import SpotSetType
    from .spot_set_type_any import SpotSetTypeAny
    from .spot_set_type_any_type import SpotSetTypeAnyType
    from .spot_set_type_areacode import SpotSetTypeAreacode
    from .spot_set_type_areacode_type import SpotSetTypeAreacodeType
    from .spot_set_type_codelength import SpotSetTypeCodelength
    from .spot_set_type_codelength_type import SpotSetTypeCodelengthType
    from .spot_set_type_codemask import SpotSetTypeCodemask
    from .spot_set_type_codemask_type import SpotSetTypeCodemaskType
    from .spot_set_type_coderange import SpotSetTypeCoderange
    from .spot_set_type_coderange_type import SpotSetTypeCoderangeType
    from .spot_set_type_extended import SpotSetTypeExtended
    from .spot_set_type_extended_operator import SpotSetTypeExtendedOperator
    from .spot_set_type_extended_type import SpotSetTypeExtendedType
    from .spot_set_type_extended_value import SpotSetTypeExtendedValue
    from .spot_set_type_list import SpotSetTypeList
    from .spot_set_type_list_restrictions import SpotSetTypeListRestrictions
    from .spot_set_type_list_type import SpotSetTypeListType
    from .spot_set_type_protocol import SpotSetTypeProtocol
    from .spot_set_type_protocol_type import SpotSetTypeProtocolType
    from .spot_set_type_technology import SpotSetTypeTechnology
    from .spot_set_type_technology_type import SpotSetTypeTechnologyType
    from .spot_set_type_type import SpotSetTypeType
    from .spot_set_type_type_type import SpotSetTypeTypeType
    from .spot_set_update import SpotSetUpdate
    from .spot_set_value import SpotSetValue
    from .subscription import Subscription
    from .technology import Technology
    from .time_created import TimeCreated
    from .time_event import TimeEvent
    from .time_expire import TimeExpire
    from .time_last_accessed import TimeLastAccessed
    from .time_moved import TimeMoved
    from .time_updated import TimeUpdated
    from .url import Url
    from .user import User
    from .version import Version
_dynamic_imports: typing.Dict[str, str] = {
    "Blob": ".blob",
    "BootCount": ".boot_count",
    "CodeHex": ".code_hex",
    "Config": ".config",
    "ConfigRequest": ".config_request",
    "Custom": ".custom",
    "Event": ".event",
    "EventTopic": ".event_topic",
    "EventTopicAction": ".event_topic_action",
    "EventTopicArgument": ".event_topic_argument",
    "EventTopicResourceType": ".event_topic_resource_type",
    "GeoCoords": ".geo_coords",
    "GeoCoordsReadOnly": ".geo_coords_read_only",
    "Id": ".id",
    "IdReadOnly": ".id_read_only",
    "IsOnline": ".is_online",
    "Item": ".item",
    "ItemList": ".item_list",
    "ItemProtocol": ".item_protocol",
    "ItemType": ".item_type",
    "ItemUpdate": ".item_update",
    "Key": ".key",
    "KeyValuePair": ".key_value_pair",
    "KeyValuePairUpdate": ".key_value_pair_update",
    "Label": ".label",
    "ListOfItemIds": ".list_of_item_ids",
    "ListOfSetIds": ".list_of_set_ids",
    "Location": ".location",
    "LocationRequest": ".location_request",
    "LocationRule": ".location_rule",
    "LocationRuleConditions": ".location_rule_conditions",
    "LocationRuleConditionsOne": ".location_rule_conditions_one",
    "LocationRuleConditionsOneToLocation": ".location_rule_conditions_one_to_location",
    "LocationRuleConditionsOneToLocationId": ".location_rule_conditions_one_to_location_id",
    "LocationRuleConditionsOneToLocationUrl": ".location_rule_conditions_one_to_location_url",
    "LocationRuleConditionsZero": ".location_rule_conditions_zero",
    "LocationRuleConditionsZeroFromLocation": ".location_rule_conditions_zero_from_location",
    "LocationRuleConditionsZeroFromLocationId": ".location_rule_conditions_zero_from_location_id",
    "LocationRuleConditionsZeroFromLocationUrl": ".location_rule_conditions_zero_from_location_url",
    "LocationRuleParameters": ".location_rule_parameters",
    "LocationRuleType": ".location_rule_type",
    "LocationRuleUpdate": ".location_rule_update",
    "LocationRuleUpdateConditions": ".location_rule_update_conditions",
    "Metadata": ".metadata",
    "MoveCount": ".move_count",
    "Name": ".name",
    "Presence": ".presence",
    "Proximity": ".proximity",
    "RequestCounter": ".request_counter",
    "ResponseDefaultResource": ".response_default_resource",
    "ResponseDefaultResourceResource": ".response_default_resource_resource",
    "ResponseEnvelope": ".response_envelope",
    "ResponseListResource": ".response_list_resource",
    "RestartRequest": ".restart_request",
    "RuleEnabled": ".rule_enabled",
    "Senses": ".senses",
    "SensesRequest": ".senses_request",
    "SerialNumber": ".serial_number",
    "Service": ".service",
    "SpotBase": ".spot_base",
    "SpotBaseAntennaReportLocationsItem": ".spot_base_antenna_report_locations_item",
    "SpotGet": ".spot_get",
    "SpotList": ".spot_list",
    "SpotSet": ".spot_set",
    "SpotSetBase": ".spot_set_base",
    "SpotSetCreate": ".spot_set_create",
    "SpotSetCreateOperator": ".spot_set_create_operator",
    "SpotSetCreateRestrictions": ".spot_set_create_restrictions",
    "SpotSetCreateType": ".spot_set_create_type",
    "SpotSetCreateValue": ".spot_set_create_value",
    "SpotSetOperator": ".spot_set_operator",
    "SpotSetRestrictions": ".spot_set_restrictions",
    "SpotSetType": ".spot_set_type",
    "SpotSetTypeAny": ".spot_set_type_any",
    "SpotSetTypeAnyType": ".spot_set_type_any_type",
    "SpotSetTypeAreacode": ".spot_set_type_areacode",
    "SpotSetTypeAreacodeType": ".spot_set_type_areacode_type",
    "SpotSetTypeCodelength": ".spot_set_type_codelength",
    "SpotSetTypeCodelengthType": ".spot_set_type_codelength_type",
    "SpotSetTypeCodemask": ".spot_set_type_codemask",
    "SpotSetTypeCodemaskType": ".spot_set_type_codemask_type",
    "SpotSetTypeCoderange": ".spot_set_type_coderange",
    "SpotSetTypeCoderangeType": ".spot_set_type_coderange_type",
    "SpotSetTypeExtended": ".spot_set_type_extended",
    "SpotSetTypeExtendedOperator": ".spot_set_type_extended_operator",
    "SpotSetTypeExtendedType": ".spot_set_type_extended_type",
    "SpotSetTypeExtendedValue": ".spot_set_type_extended_value",
    "SpotSetTypeList": ".spot_set_type_list",
    "SpotSetTypeListRestrictions": ".spot_set_type_list_restrictions",
    "SpotSetTypeListType": ".spot_set_type_list_type",
    "SpotSetTypeProtocol": ".spot_set_type_protocol",
    "SpotSetTypeProtocolType": ".spot_set_type_protocol_type",
    "SpotSetTypeTechnology": ".spot_set_type_technology",
    "SpotSetTypeTechnologyType": ".spot_set_type_technology_type",
    "SpotSetTypeType": ".spot_set_type_type",
    "SpotSetTypeTypeType": ".spot_set_type_type_type",
    "SpotSetUpdate": ".spot_set_update",
    "SpotSetValue": ".spot_set_value",
    "Subscription": ".subscription",
    "Technology": ".technology",
    "TimeCreated": ".time_created",
    "TimeEvent": ".time_event",
    "TimeExpire": ".time_expire",
    "TimeLastAccessed": ".time_last_accessed",
    "TimeMoved": ".time_moved",
    "TimeUpdated": ".time_updated",
    "Url": ".url",
    "User": ".user",
    "Version": ".version",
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
    "Blob",
    "BootCount",
    "CodeHex",
    "Config",
    "ConfigRequest",
    "Custom",
    "Event",
    "EventTopic",
    "EventTopicAction",
    "EventTopicArgument",
    "EventTopicResourceType",
    "GeoCoords",
    "GeoCoordsReadOnly",
    "Id",
    "IdReadOnly",
    "IsOnline",
    "Item",
    "ItemList",
    "ItemProtocol",
    "ItemType",
    "ItemUpdate",
    "Key",
    "KeyValuePair",
    "KeyValuePairUpdate",
    "Label",
    "ListOfItemIds",
    "ListOfSetIds",
    "Location",
    "LocationRequest",
    "LocationRule",
    "LocationRuleConditions",
    "LocationRuleConditionsOne",
    "LocationRuleConditionsOneToLocation",
    "LocationRuleConditionsOneToLocationId",
    "LocationRuleConditionsOneToLocationUrl",
    "LocationRuleConditionsZero",
    "LocationRuleConditionsZeroFromLocation",
    "LocationRuleConditionsZeroFromLocationId",
    "LocationRuleConditionsZeroFromLocationUrl",
    "LocationRuleParameters",
    "LocationRuleType",
    "LocationRuleUpdate",
    "LocationRuleUpdateConditions",
    "Metadata",
    "MoveCount",
    "Name",
    "Presence",
    "Proximity",
    "RequestCounter",
    "ResponseDefaultResource",
    "ResponseDefaultResourceResource",
    "ResponseEnvelope",
    "ResponseListResource",
    "RestartRequest",
    "RuleEnabled",
    "Senses",
    "SensesRequest",
    "SerialNumber",
    "Service",
    "SpotBase",
    "SpotBaseAntennaReportLocationsItem",
    "SpotGet",
    "SpotList",
    "SpotSet",
    "SpotSetBase",
    "SpotSetCreate",
    "SpotSetCreateOperator",
    "SpotSetCreateRestrictions",
    "SpotSetCreateType",
    "SpotSetCreateValue",
    "SpotSetOperator",
    "SpotSetRestrictions",
    "SpotSetType",
    "SpotSetTypeAny",
    "SpotSetTypeAnyType",
    "SpotSetTypeAreacode",
    "SpotSetTypeAreacodeType",
    "SpotSetTypeCodelength",
    "SpotSetTypeCodelengthType",
    "SpotSetTypeCodemask",
    "SpotSetTypeCodemaskType",
    "SpotSetTypeCoderange",
    "SpotSetTypeCoderangeType",
    "SpotSetTypeExtended",
    "SpotSetTypeExtendedOperator",
    "SpotSetTypeExtendedType",
    "SpotSetTypeExtendedValue",
    "SpotSetTypeList",
    "SpotSetTypeListRestrictions",
    "SpotSetTypeListType",
    "SpotSetTypeProtocol",
    "SpotSetTypeProtocolType",
    "SpotSetTypeTechnology",
    "SpotSetTypeTechnologyType",
    "SpotSetTypeType",
    "SpotSetTypeTypeType",
    "SpotSetUpdate",
    "SpotSetValue",
    "Subscription",
    "Technology",
    "TimeCreated",
    "TimeEvent",
    "TimeExpire",
    "TimeLastAccessed",
    "TimeMoved",
    "TimeUpdated",
    "Url",
    "User",
    "Version",
]
