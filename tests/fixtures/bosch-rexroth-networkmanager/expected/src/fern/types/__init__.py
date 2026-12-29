



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .access_point import AccessPoint
    from .arp_parameters import ArpParameters
    from .arp_protocol_hardware_id import ArpProtocolHardwareId
    from .arp_result import ArpResult
    from .auth_method_configuration_types import AuthMethodConfigurationTypes
    from .check_http_parameters import CheckHttpParameters
    from .check_http_result import CheckHttpResult
    from .configuration_base import ConfigurationBase
    from .dhcp_identifiers import DhcpIdentifiers
    from .dhcp_options import DhcpOptions
    from .dhcp_overrides import DhcpOverrides
    from .eap_authentication import EapAuthentication
    from .eap_authentication_phase2auth import EapAuthenticationPhase2Auth
    from .eappeap_config import EappeapConfig
    from .eappeap_config_all_of import EappeapConfigAllOf
    from .eappeap_config_all_of_config_type import EappeapConfigAllOfConfigType
    from .eaptls_config import EaptlsConfig
    from .eaptls_config_all_of import EaptlsConfigAllOf
    from .eaptls_config_all_of_config_type import EaptlsConfigAllOfConfigType
    from .eapttls_config import EapttlsConfig
    from .eapttls_config_all_of import EapttlsConfigAllOf
    from .eapttls_config_all_of_config_type import EapttlsConfigAllOfConfigType
    from .host_entries import HostEntries
    from .host_entry import HostEntry
    from .interface import Interface
    from .interface_configuration import InterfaceConfiguration
    from .interface_configuration_dhcp_overrides import InterfaceConfigurationDhcpOverrides
    from .interface_name import InterfaceName
    from .interface_names import InterfaceNames
    from .interfaces import Interfaces
    from .ip_address import IpAddress
    from .ip_address_kinds import IpAddressKinds
    from .ip_addresses import IpAddresses
    from .ip_route import IpRoute
    from .ip_routes import IpRoutes
    from .kinds import Kinds
    from .mac_addresses import MacAddresses
    from .modes import Modes
    from .mtu import Mtu
    from .name_server import NameServer
    from .oauth_scope import OauthScope
    from .one_of_configurations import OneOfConfigurations
    from .one_of_service import OneOfService
    from .one_of_service_configuration import OneOfServiceConfiguration
    from .one_of_task import OneOfTask
    from .one_of_tasks import OneOfTasks
    from .open_wifi_config import OpenWifiConfig
    from .open_wifi_config_all_of import OpenWifiConfigAllOf
    from .open_wifi_config_all_of_config_type import OpenWifiConfigAllOfConfigType
    from .ping_parameters import PingParameters
    from .problem import Problem
    from .problem_severity import ProblemSeverity
    from .proxy import Proxy
    from .proxy_server import ProxyServer
    from .psk_config import PskConfig
    from .psk_config_all_of import PskConfigAllOf
    from .psk_config_all_of_config_type import PskConfigAllOfConfigType
    from .route import Route
    from .security_config import SecurityConfig
    from .security_protocol import SecurityProtocol
    from .security_protocols import SecurityProtocols
    from .service import Service
    from .service_gratuitous_arp_configuration import ServiceGratuitousArpConfiguration
    from .service_name import ServiceName
    from .services import Services
    from .ssi_ds import SsiDs
    from .ssid import Ssid
    from .ssid_all_of import SsidAllOf
    from .ssid_properties import SsidProperties
    from .state import State
    from .task import Task
    from .task_arp import TaskArp
    from .task_arp_all_of import TaskArpAllOf
    from .task_arp_all_of_action import TaskArpAllOfAction
    from .task_arp_all_of_result import TaskArpAllOfResult
    from .task_check_http import TaskCheckHttp
    from .task_check_http_all_of import TaskCheckHttpAllOf
    from .task_check_http_all_of_action import TaskCheckHttpAllOfAction
    from .task_check_http_all_of_result import TaskCheckHttpAllOfResult
    from .task_ping import TaskPing
    from .task_ping_all_of import TaskPingAllOf
    from .task_ping_all_of_action import TaskPingAllOfAction
    from .task_ping_all_of_result import TaskPingAllOfResult
    from .task_state import TaskState
    from .traffic import Traffic
_dynamic_imports: typing.Dict[str, str] = {
    "AccessPoint": ".access_point",
    "ArpParameters": ".arp_parameters",
    "ArpProtocolHardwareId": ".arp_protocol_hardware_id",
    "ArpResult": ".arp_result",
    "AuthMethodConfigurationTypes": ".auth_method_configuration_types",
    "CheckHttpParameters": ".check_http_parameters",
    "CheckHttpResult": ".check_http_result",
    "ConfigurationBase": ".configuration_base",
    "DhcpIdentifiers": ".dhcp_identifiers",
    "DhcpOptions": ".dhcp_options",
    "DhcpOverrides": ".dhcp_overrides",
    "EapAuthentication": ".eap_authentication",
    "EapAuthenticationPhase2Auth": ".eap_authentication_phase2auth",
    "EappeapConfig": ".eappeap_config",
    "EappeapConfigAllOf": ".eappeap_config_all_of",
    "EappeapConfigAllOfConfigType": ".eappeap_config_all_of_config_type",
    "EaptlsConfig": ".eaptls_config",
    "EaptlsConfigAllOf": ".eaptls_config_all_of",
    "EaptlsConfigAllOfConfigType": ".eaptls_config_all_of_config_type",
    "EapttlsConfig": ".eapttls_config",
    "EapttlsConfigAllOf": ".eapttls_config_all_of",
    "EapttlsConfigAllOfConfigType": ".eapttls_config_all_of_config_type",
    "HostEntries": ".host_entries",
    "HostEntry": ".host_entry",
    "Interface": ".interface",
    "InterfaceConfiguration": ".interface_configuration",
    "InterfaceConfigurationDhcpOverrides": ".interface_configuration_dhcp_overrides",
    "InterfaceName": ".interface_name",
    "InterfaceNames": ".interface_names",
    "Interfaces": ".interfaces",
    "IpAddress": ".ip_address",
    "IpAddressKinds": ".ip_address_kinds",
    "IpAddresses": ".ip_addresses",
    "IpRoute": ".ip_route",
    "IpRoutes": ".ip_routes",
    "Kinds": ".kinds",
    "MacAddresses": ".mac_addresses",
    "Modes": ".modes",
    "Mtu": ".mtu",
    "NameServer": ".name_server",
    "OauthScope": ".oauth_scope",
    "OneOfConfigurations": ".one_of_configurations",
    "OneOfService": ".one_of_service",
    "OneOfServiceConfiguration": ".one_of_service_configuration",
    "OneOfTask": ".one_of_task",
    "OneOfTasks": ".one_of_tasks",
    "OpenWifiConfig": ".open_wifi_config",
    "OpenWifiConfigAllOf": ".open_wifi_config_all_of",
    "OpenWifiConfigAllOfConfigType": ".open_wifi_config_all_of_config_type",
    "PingParameters": ".ping_parameters",
    "Problem": ".problem",
    "ProblemSeverity": ".problem_severity",
    "Proxy": ".proxy",
    "ProxyServer": ".proxy_server",
    "PskConfig": ".psk_config",
    "PskConfigAllOf": ".psk_config_all_of",
    "PskConfigAllOfConfigType": ".psk_config_all_of_config_type",
    "Route": ".route",
    "SecurityConfig": ".security_config",
    "SecurityProtocol": ".security_protocol",
    "SecurityProtocols": ".security_protocols",
    "Service": ".service",
    "ServiceGratuitousArpConfiguration": ".service_gratuitous_arp_configuration",
    "ServiceName": ".service_name",
    "Services": ".services",
    "SsiDs": ".ssi_ds",
    "Ssid": ".ssid",
    "SsidAllOf": ".ssid_all_of",
    "SsidProperties": ".ssid_properties",
    "State": ".state",
    "Task": ".task",
    "TaskArp": ".task_arp",
    "TaskArpAllOf": ".task_arp_all_of",
    "TaskArpAllOfAction": ".task_arp_all_of_action",
    "TaskArpAllOfResult": ".task_arp_all_of_result",
    "TaskCheckHttp": ".task_check_http",
    "TaskCheckHttpAllOf": ".task_check_http_all_of",
    "TaskCheckHttpAllOfAction": ".task_check_http_all_of_action",
    "TaskCheckHttpAllOfResult": ".task_check_http_all_of_result",
    "TaskPing": ".task_ping",
    "TaskPingAllOf": ".task_ping_all_of",
    "TaskPingAllOfAction": ".task_ping_all_of_action",
    "TaskPingAllOfResult": ".task_ping_all_of_result",
    "TaskState": ".task_state",
    "Traffic": ".traffic",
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
    "AccessPoint",
    "ArpParameters",
    "ArpProtocolHardwareId",
    "ArpResult",
    "AuthMethodConfigurationTypes",
    "CheckHttpParameters",
    "CheckHttpResult",
    "ConfigurationBase",
    "DhcpIdentifiers",
    "DhcpOptions",
    "DhcpOverrides",
    "EapAuthentication",
    "EapAuthenticationPhase2Auth",
    "EappeapConfig",
    "EappeapConfigAllOf",
    "EappeapConfigAllOfConfigType",
    "EaptlsConfig",
    "EaptlsConfigAllOf",
    "EaptlsConfigAllOfConfigType",
    "EapttlsConfig",
    "EapttlsConfigAllOf",
    "EapttlsConfigAllOfConfigType",
    "HostEntries",
    "HostEntry",
    "Interface",
    "InterfaceConfiguration",
    "InterfaceConfigurationDhcpOverrides",
    "InterfaceName",
    "InterfaceNames",
    "Interfaces",
    "IpAddress",
    "IpAddressKinds",
    "IpAddresses",
    "IpRoute",
    "IpRoutes",
    "Kinds",
    "MacAddresses",
    "Modes",
    "Mtu",
    "NameServer",
    "OauthScope",
    "OneOfConfigurations",
    "OneOfService",
    "OneOfServiceConfiguration",
    "OneOfTask",
    "OneOfTasks",
    "OpenWifiConfig",
    "OpenWifiConfigAllOf",
    "OpenWifiConfigAllOfConfigType",
    "PingParameters",
    "Problem",
    "ProblemSeverity",
    "Proxy",
    "ProxyServer",
    "PskConfig",
    "PskConfigAllOf",
    "PskConfigAllOfConfigType",
    "Route",
    "SecurityConfig",
    "SecurityProtocol",
    "SecurityProtocols",
    "Service",
    "ServiceGratuitousArpConfiguration",
    "ServiceName",
    "Services",
    "SsiDs",
    "Ssid",
    "SsidAllOf",
    "SsidProperties",
    "State",
    "Task",
    "TaskArp",
    "TaskArpAllOf",
    "TaskArpAllOfAction",
    "TaskArpAllOfResult",
    "TaskCheckHttp",
    "TaskCheckHttpAllOf",
    "TaskCheckHttpAllOfAction",
    "TaskCheckHttpAllOfResult",
    "TaskPing",
    "TaskPingAllOf",
    "TaskPingAllOfAction",
    "TaskPingAllOfResult",
    "TaskState",
    "Traffic",
]
