



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        GetApiV2MqttPropertiesResponse,
        GetApiV2MqttPropertiesResponseDefaults,
        GetApiV2MqttPropertiesResponseDefaultsCustomizations,
        GetApiV2MqttPropertiesResponseDefaultsIdentity,
        GetApiV2MqttStatusResponse,
        GetApiV2MqttStatusResponseState,
        GetApiV2MqttStatusResponseStats,
        GetApiV2MqttStatusResponseStatsConnection,
        GetApiV2MqttStatusResponseStatsMessages,
        GetApiV2MqttStatusResponseStatsMessagesBytes,
        GetApiV2MqttStatusResponseStatsMessagesCount,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2MqttPropertiesResponse": ".types",
    "GetApiV2MqttPropertiesResponseDefaults": ".types",
    "GetApiV2MqttPropertiesResponseDefaultsCustomizations": ".types",
    "GetApiV2MqttPropertiesResponseDefaultsIdentity": ".types",
    "GetApiV2MqttStatusResponse": ".types",
    "GetApiV2MqttStatusResponseState": ".types",
    "GetApiV2MqttStatusResponseStats": ".types",
    "GetApiV2MqttStatusResponseStatsConnection": ".types",
    "GetApiV2MqttStatusResponseStatsMessages": ".types",
    "GetApiV2MqttStatusResponseStatsMessagesBytes": ".types",
    "GetApiV2MqttStatusResponseStatsMessagesCount": ".types",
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
