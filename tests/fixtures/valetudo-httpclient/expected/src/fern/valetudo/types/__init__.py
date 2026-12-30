



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v2valetudo_config_customizations_response import GetApiV2ValetudoConfigCustomizationsResponse
    from .get_api_v2valetudo_config_interfaces_http_auth_basic_response import (
        GetApiV2ValetudoConfigInterfacesHttpAuthBasicResponse,
    )
    from .get_api_v2valetudo_config_interfaces_mqtt_response import GetApiV2ValetudoConfigInterfacesMqttResponse
    from .get_api_v2valetudo_config_interfaces_mqtt_response_connection import (
        GetApiV2ValetudoConfigInterfacesMqttResponseConnection,
    )
    from .get_api_v2valetudo_config_interfaces_mqtt_response_connection_authentication import (
        GetApiV2ValetudoConfigInterfacesMqttResponseConnectionAuthentication,
    )
    from .get_api_v2valetudo_config_interfaces_mqtt_response_connection_authentication_client_certificate import (
        GetApiV2ValetudoConfigInterfacesMqttResponseConnectionAuthenticationClientCertificate,
    )
    from .get_api_v2valetudo_config_interfaces_mqtt_response_connection_authentication_credentials import (
        GetApiV2ValetudoConfigInterfacesMqttResponseConnectionAuthenticationCredentials,
    )
    from .get_api_v2valetudo_config_interfaces_mqtt_response_connection_tls import (
        GetApiV2ValetudoConfigInterfacesMqttResponseConnectionTls,
    )
    from .get_api_v2valetudo_config_interfaces_mqtt_response_customizations import (
        GetApiV2ValetudoConfigInterfacesMqttResponseCustomizations,
    )
    from .get_api_v2valetudo_config_interfaces_mqtt_response_identity import (
        GetApiV2ValetudoConfigInterfacesMqttResponseIdentity,
    )
    from .get_api_v2valetudo_config_interfaces_mqtt_response_interfaces import (
        GetApiV2ValetudoConfigInterfacesMqttResponseInterfaces,
    )
    from .get_api_v2valetudo_config_interfaces_mqtt_response_interfaces_homeassistant import (
        GetApiV2ValetudoConfigInterfacesMqttResponseInterfacesHomeassistant,
    )
    from .get_api_v2valetudo_config_interfaces_mqtt_response_interfaces_homie import (
        GetApiV2ValetudoConfigInterfacesMqttResponseInterfacesHomie,
    )
    from .get_api_v2valetudo_config_interfaces_mqtt_response_optional_exposed_capabilities_item import (
        GetApiV2ValetudoConfigInterfacesMqttResponseOptionalExposedCapabilitiesItem,
    )
    from .get_api_v2valetudo_log_level_response import GetApiV2ValetudoLogLevelResponse
    from .get_api_v2valetudo_response import GetApiV2ValetudoResponse
    from .get_api_v2valetudo_version_response import GetApiV2ValetudoVersionResponse
    from .put_api_v2valetudo_action_request_action import PutApiV2ValetudoActionRequestAction
    from .put_api_v2valetudo_config_interfaces_mqtt_request_connection import (
        PutApiV2ValetudoConfigInterfacesMqttRequestConnection,
    )
    from .put_api_v2valetudo_config_interfaces_mqtt_request_connection_authentication import (
        PutApiV2ValetudoConfigInterfacesMqttRequestConnectionAuthentication,
    )
    from .put_api_v2valetudo_config_interfaces_mqtt_request_connection_authentication_client_certificate import (
        PutApiV2ValetudoConfigInterfacesMqttRequestConnectionAuthenticationClientCertificate,
    )
    from .put_api_v2valetudo_config_interfaces_mqtt_request_connection_authentication_credentials import (
        PutApiV2ValetudoConfigInterfacesMqttRequestConnectionAuthenticationCredentials,
    )
    from .put_api_v2valetudo_config_interfaces_mqtt_request_connection_tls import (
        PutApiV2ValetudoConfigInterfacesMqttRequestConnectionTls,
    )
    from .put_api_v2valetudo_config_interfaces_mqtt_request_customizations import (
        PutApiV2ValetudoConfigInterfacesMqttRequestCustomizations,
    )
    from .put_api_v2valetudo_config_interfaces_mqtt_request_identity import (
        PutApiV2ValetudoConfigInterfacesMqttRequestIdentity,
    )
    from .put_api_v2valetudo_config_interfaces_mqtt_request_interfaces import (
        PutApiV2ValetudoConfigInterfacesMqttRequestInterfaces,
    )
    from .put_api_v2valetudo_config_interfaces_mqtt_request_interfaces_homeassistant import (
        PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomeassistant,
    )
    from .put_api_v2valetudo_config_interfaces_mqtt_request_interfaces_homie import (
        PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomie,
    )
    from .put_api_v2valetudo_config_interfaces_mqtt_request_optional_exposed_capabilities_item import (
        PutApiV2ValetudoConfigInterfacesMqttRequestOptionalExposedCapabilitiesItem,
    )
    from .put_api_v2valetudo_log_level_request_level import PutApiV2ValetudoLogLevelRequestLevel
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2ValetudoConfigCustomizationsResponse": ".get_api_v2valetudo_config_customizations_response",
    "GetApiV2ValetudoConfigInterfacesHttpAuthBasicResponse": ".get_api_v2valetudo_config_interfaces_http_auth_basic_response",
    "GetApiV2ValetudoConfigInterfacesMqttResponse": ".get_api_v2valetudo_config_interfaces_mqtt_response",
    "GetApiV2ValetudoConfigInterfacesMqttResponseConnection": ".get_api_v2valetudo_config_interfaces_mqtt_response_connection",
    "GetApiV2ValetudoConfigInterfacesMqttResponseConnectionAuthentication": ".get_api_v2valetudo_config_interfaces_mqtt_response_connection_authentication",
    "GetApiV2ValetudoConfigInterfacesMqttResponseConnectionAuthenticationClientCertificate": ".get_api_v2valetudo_config_interfaces_mqtt_response_connection_authentication_client_certificate",
    "GetApiV2ValetudoConfigInterfacesMqttResponseConnectionAuthenticationCredentials": ".get_api_v2valetudo_config_interfaces_mqtt_response_connection_authentication_credentials",
    "GetApiV2ValetudoConfigInterfacesMqttResponseConnectionTls": ".get_api_v2valetudo_config_interfaces_mqtt_response_connection_tls",
    "GetApiV2ValetudoConfigInterfacesMqttResponseCustomizations": ".get_api_v2valetudo_config_interfaces_mqtt_response_customizations",
    "GetApiV2ValetudoConfigInterfacesMqttResponseIdentity": ".get_api_v2valetudo_config_interfaces_mqtt_response_identity",
    "GetApiV2ValetudoConfigInterfacesMqttResponseInterfaces": ".get_api_v2valetudo_config_interfaces_mqtt_response_interfaces",
    "GetApiV2ValetudoConfigInterfacesMqttResponseInterfacesHomeassistant": ".get_api_v2valetudo_config_interfaces_mqtt_response_interfaces_homeassistant",
    "GetApiV2ValetudoConfigInterfacesMqttResponseInterfacesHomie": ".get_api_v2valetudo_config_interfaces_mqtt_response_interfaces_homie",
    "GetApiV2ValetudoConfigInterfacesMqttResponseOptionalExposedCapabilitiesItem": ".get_api_v2valetudo_config_interfaces_mqtt_response_optional_exposed_capabilities_item",
    "GetApiV2ValetudoLogLevelResponse": ".get_api_v2valetudo_log_level_response",
    "GetApiV2ValetudoResponse": ".get_api_v2valetudo_response",
    "GetApiV2ValetudoVersionResponse": ".get_api_v2valetudo_version_response",
    "PutApiV2ValetudoActionRequestAction": ".put_api_v2valetudo_action_request_action",
    "PutApiV2ValetudoConfigInterfacesMqttRequestConnection": ".put_api_v2valetudo_config_interfaces_mqtt_request_connection",
    "PutApiV2ValetudoConfigInterfacesMqttRequestConnectionAuthentication": ".put_api_v2valetudo_config_interfaces_mqtt_request_connection_authentication",
    "PutApiV2ValetudoConfigInterfacesMqttRequestConnectionAuthenticationClientCertificate": ".put_api_v2valetudo_config_interfaces_mqtt_request_connection_authentication_client_certificate",
    "PutApiV2ValetudoConfigInterfacesMqttRequestConnectionAuthenticationCredentials": ".put_api_v2valetudo_config_interfaces_mqtt_request_connection_authentication_credentials",
    "PutApiV2ValetudoConfigInterfacesMqttRequestConnectionTls": ".put_api_v2valetudo_config_interfaces_mqtt_request_connection_tls",
    "PutApiV2ValetudoConfigInterfacesMqttRequestCustomizations": ".put_api_v2valetudo_config_interfaces_mqtt_request_customizations",
    "PutApiV2ValetudoConfigInterfacesMqttRequestIdentity": ".put_api_v2valetudo_config_interfaces_mqtt_request_identity",
    "PutApiV2ValetudoConfigInterfacesMqttRequestInterfaces": ".put_api_v2valetudo_config_interfaces_mqtt_request_interfaces",
    "PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomeassistant": ".put_api_v2valetudo_config_interfaces_mqtt_request_interfaces_homeassistant",
    "PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomie": ".put_api_v2valetudo_config_interfaces_mqtt_request_interfaces_homie",
    "PutApiV2ValetudoConfigInterfacesMqttRequestOptionalExposedCapabilitiesItem": ".put_api_v2valetudo_config_interfaces_mqtt_request_optional_exposed_capabilities_item",
    "PutApiV2ValetudoLogLevelRequestLevel": ".put_api_v2valetudo_log_level_request_level",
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
    "GetApiV2ValetudoConfigCustomizationsResponse",
    "GetApiV2ValetudoConfigInterfacesHttpAuthBasicResponse",
    "GetApiV2ValetudoConfigInterfacesMqttResponse",
    "GetApiV2ValetudoConfigInterfacesMqttResponseConnection",
    "GetApiV2ValetudoConfigInterfacesMqttResponseConnectionAuthentication",
    "GetApiV2ValetudoConfigInterfacesMqttResponseConnectionAuthenticationClientCertificate",
    "GetApiV2ValetudoConfigInterfacesMqttResponseConnectionAuthenticationCredentials",
    "GetApiV2ValetudoConfigInterfacesMqttResponseConnectionTls",
    "GetApiV2ValetudoConfigInterfacesMqttResponseCustomizations",
    "GetApiV2ValetudoConfigInterfacesMqttResponseIdentity",
    "GetApiV2ValetudoConfigInterfacesMqttResponseInterfaces",
    "GetApiV2ValetudoConfigInterfacesMqttResponseInterfacesHomeassistant",
    "GetApiV2ValetudoConfigInterfacesMqttResponseInterfacesHomie",
    "GetApiV2ValetudoConfigInterfacesMqttResponseOptionalExposedCapabilitiesItem",
    "GetApiV2ValetudoLogLevelResponse",
    "GetApiV2ValetudoResponse",
    "GetApiV2ValetudoVersionResponse",
    "PutApiV2ValetudoActionRequestAction",
    "PutApiV2ValetudoConfigInterfacesMqttRequestConnection",
    "PutApiV2ValetudoConfigInterfacesMqttRequestConnectionAuthentication",
    "PutApiV2ValetudoConfigInterfacesMqttRequestConnectionAuthenticationClientCertificate",
    "PutApiV2ValetudoConfigInterfacesMqttRequestConnectionAuthenticationCredentials",
    "PutApiV2ValetudoConfigInterfacesMqttRequestConnectionTls",
    "PutApiV2ValetudoConfigInterfacesMqttRequestCustomizations",
    "PutApiV2ValetudoConfigInterfacesMqttRequestIdentity",
    "PutApiV2ValetudoConfigInterfacesMqttRequestInterfaces",
    "PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomeassistant",
    "PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomie",
    "PutApiV2ValetudoConfigInterfacesMqttRequestOptionalExposedCapabilitiesItem",
    "PutApiV2ValetudoLogLevelRequestLevel",
]
