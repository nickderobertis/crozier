



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v2mqtt_properties_response import GetApiV2MqttPropertiesResponse
    from .get_api_v2mqtt_properties_response_defaults import GetApiV2MqttPropertiesResponseDefaults
    from .get_api_v2mqtt_properties_response_defaults_customizations import (
        GetApiV2MqttPropertiesResponseDefaultsCustomizations,
    )
    from .get_api_v2mqtt_properties_response_defaults_identity import GetApiV2MqttPropertiesResponseDefaultsIdentity
    from .get_api_v2mqtt_status_response import GetApiV2MqttStatusResponse
    from .get_api_v2mqtt_status_response_state import GetApiV2MqttStatusResponseState
    from .get_api_v2mqtt_status_response_stats import GetApiV2MqttStatusResponseStats
    from .get_api_v2mqtt_status_response_stats_connection import GetApiV2MqttStatusResponseStatsConnection
    from .get_api_v2mqtt_status_response_stats_messages import GetApiV2MqttStatusResponseStatsMessages
    from .get_api_v2mqtt_status_response_stats_messages_bytes import GetApiV2MqttStatusResponseStatsMessagesBytes
    from .get_api_v2mqtt_status_response_stats_messages_count import GetApiV2MqttStatusResponseStatsMessagesCount
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2MqttPropertiesResponse": ".get_api_v2mqtt_properties_response",
    "GetApiV2MqttPropertiesResponseDefaults": ".get_api_v2mqtt_properties_response_defaults",
    "GetApiV2MqttPropertiesResponseDefaultsCustomizations": ".get_api_v2mqtt_properties_response_defaults_customizations",
    "GetApiV2MqttPropertiesResponseDefaultsIdentity": ".get_api_v2mqtt_properties_response_defaults_identity",
    "GetApiV2MqttStatusResponse": ".get_api_v2mqtt_status_response",
    "GetApiV2MqttStatusResponseState": ".get_api_v2mqtt_status_response_state",
    "GetApiV2MqttStatusResponseStats": ".get_api_v2mqtt_status_response_stats",
    "GetApiV2MqttStatusResponseStatsConnection": ".get_api_v2mqtt_status_response_stats_connection",
    "GetApiV2MqttStatusResponseStatsMessages": ".get_api_v2mqtt_status_response_stats_messages",
    "GetApiV2MqttStatusResponseStatsMessagesBytes": ".get_api_v2mqtt_status_response_stats_messages_bytes",
    "GetApiV2MqttStatusResponseStatsMessagesCount": ".get_api_v2mqtt_status_response_stats_messages_count",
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
    "GetApiV2MqttPropertiesResponse",
    "GetApiV2MqttPropertiesResponseDefaults",
    "GetApiV2MqttPropertiesResponseDefaultsCustomizations",
    "GetApiV2MqttPropertiesResponseDefaultsIdentity",
    "GetApiV2MqttStatusResponse",
    "GetApiV2MqttStatusResponseState",
    "GetApiV2MqttStatusResponseStats",
    "GetApiV2MqttStatusResponseStatsConnection",
    "GetApiV2MqttStatusResponseStatsMessages",
    "GetApiV2MqttStatusResponseStatsMessagesBytes",
    "GetApiV2MqttStatusResponseStatsMessagesCount",
]
