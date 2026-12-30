



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        GetApiV2ValetudoConfigCustomizationsResponse,
        GetApiV2ValetudoConfigInterfacesHttpAuthBasicResponse,
        GetApiV2ValetudoConfigInterfacesMqttResponse,
        GetApiV2ValetudoConfigInterfacesMqttResponseConnection,
        GetApiV2ValetudoConfigInterfacesMqttResponseConnectionAuthentication,
        GetApiV2ValetudoConfigInterfacesMqttResponseConnectionAuthenticationClientCertificate,
        GetApiV2ValetudoConfigInterfacesMqttResponseConnectionAuthenticationCredentials,
        GetApiV2ValetudoConfigInterfacesMqttResponseConnectionTls,
        GetApiV2ValetudoConfigInterfacesMqttResponseCustomizations,
        GetApiV2ValetudoConfigInterfacesMqttResponseIdentity,
        GetApiV2ValetudoConfigInterfacesMqttResponseInterfaces,
        GetApiV2ValetudoConfigInterfacesMqttResponseInterfacesHomeassistant,
        GetApiV2ValetudoConfigInterfacesMqttResponseInterfacesHomie,
        GetApiV2ValetudoConfigInterfacesMqttResponseOptionalExposedCapabilitiesItem,
        GetApiV2ValetudoLogLevelResponse,
        GetApiV2ValetudoResponse,
        GetApiV2ValetudoVersionResponse,
        PutApiV2ValetudoActionRequestAction,
        PutApiV2ValetudoConfigInterfacesMqttRequestConnection,
        PutApiV2ValetudoConfigInterfacesMqttRequestConnectionAuthentication,
        PutApiV2ValetudoConfigInterfacesMqttRequestConnectionAuthenticationClientCertificate,
        PutApiV2ValetudoConfigInterfacesMqttRequestConnectionAuthenticationCredentials,
        PutApiV2ValetudoConfigInterfacesMqttRequestConnectionTls,
        PutApiV2ValetudoConfigInterfacesMqttRequestCustomizations,
        PutApiV2ValetudoConfigInterfacesMqttRequestIdentity,
        PutApiV2ValetudoConfigInterfacesMqttRequestInterfaces,
        PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomeassistant,
        PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomie,
        PutApiV2ValetudoConfigInterfacesMqttRequestOptionalExposedCapabilitiesItem,
        PutApiV2ValetudoLogLevelRequestLevel,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2ValetudoConfigCustomizationsResponse": ".types",
    "GetApiV2ValetudoConfigInterfacesHttpAuthBasicResponse": ".types",
    "GetApiV2ValetudoConfigInterfacesMqttResponse": ".types",
    "GetApiV2ValetudoConfigInterfacesMqttResponseConnection": ".types",
    "GetApiV2ValetudoConfigInterfacesMqttResponseConnectionAuthentication": ".types",
    "GetApiV2ValetudoConfigInterfacesMqttResponseConnectionAuthenticationClientCertificate": ".types",
    "GetApiV2ValetudoConfigInterfacesMqttResponseConnectionAuthenticationCredentials": ".types",
    "GetApiV2ValetudoConfigInterfacesMqttResponseConnectionTls": ".types",
    "GetApiV2ValetudoConfigInterfacesMqttResponseCustomizations": ".types",
    "GetApiV2ValetudoConfigInterfacesMqttResponseIdentity": ".types",
    "GetApiV2ValetudoConfigInterfacesMqttResponseInterfaces": ".types",
    "GetApiV2ValetudoConfigInterfacesMqttResponseInterfacesHomeassistant": ".types",
    "GetApiV2ValetudoConfigInterfacesMqttResponseInterfacesHomie": ".types",
    "GetApiV2ValetudoConfigInterfacesMqttResponseOptionalExposedCapabilitiesItem": ".types",
    "GetApiV2ValetudoLogLevelResponse": ".types",
    "GetApiV2ValetudoResponse": ".types",
    "GetApiV2ValetudoVersionResponse": ".types",
    "PutApiV2ValetudoActionRequestAction": ".types",
    "PutApiV2ValetudoConfigInterfacesMqttRequestConnection": ".types",
    "PutApiV2ValetudoConfigInterfacesMqttRequestConnectionAuthentication": ".types",
    "PutApiV2ValetudoConfigInterfacesMqttRequestConnectionAuthenticationClientCertificate": ".types",
    "PutApiV2ValetudoConfigInterfacesMqttRequestConnectionAuthenticationCredentials": ".types",
    "PutApiV2ValetudoConfigInterfacesMqttRequestConnectionTls": ".types",
    "PutApiV2ValetudoConfigInterfacesMqttRequestCustomizations": ".types",
    "PutApiV2ValetudoConfigInterfacesMqttRequestIdentity": ".types",
    "PutApiV2ValetudoConfigInterfacesMqttRequestInterfaces": ".types",
    "PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomeassistant": ".types",
    "PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomie": ".types",
    "PutApiV2ValetudoConfigInterfacesMqttRequestOptionalExposedCapabilitiesItem": ".types",
    "PutApiV2ValetudoLogLevelRequestLevel": ".types",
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
