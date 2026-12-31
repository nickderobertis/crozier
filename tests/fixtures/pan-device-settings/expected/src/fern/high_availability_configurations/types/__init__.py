



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .autocomplete_ha_gateways_request_interface_type import AutocompleteHaGatewaysRequestInterfaceType
    from .autocomplete_ha_netmasks_request_interface_type import AutocompleteHaNetmasksRequestInterfaceType
    from .autocomplete_ha_ports_request_interface_type import AutocompleteHaPortsRequestInterfaceType
    from .autocomplete_haip_addresses_request_interface_type import AutocompleteHaipAddressesRequestInterfaceType
    from .delete_ha_configuration_response import DeleteHaConfigurationResponse
_dynamic_imports: typing.Dict[str, str] = {
    "AutocompleteHaGatewaysRequestInterfaceType": ".autocomplete_ha_gateways_request_interface_type",
    "AutocompleteHaNetmasksRequestInterfaceType": ".autocomplete_ha_netmasks_request_interface_type",
    "AutocompleteHaPortsRequestInterfaceType": ".autocomplete_ha_ports_request_interface_type",
    "AutocompleteHaipAddressesRequestInterfaceType": ".autocomplete_haip_addresses_request_interface_type",
    "DeleteHaConfigurationResponse": ".delete_ha_configuration_response",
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
    "AutocompleteHaGatewaysRequestInterfaceType",
    "AutocompleteHaNetmasksRequestInterfaceType",
    "AutocompleteHaPortsRequestInterfaceType",
    "AutocompleteHaipAddressesRequestInterfaceType",
    "DeleteHaConfigurationResponse",
]
