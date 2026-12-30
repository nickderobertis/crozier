



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .saml_connections_beta_create_new_connection_request_attribute_mapping import (
        SamlConnectionsBetaCreateNewConnectionRequestAttributeMapping,
    )
    from .saml_connections_beta_create_new_connection_request_provider import (
        SamlConnectionsBetaCreateNewConnectionRequestProvider,
    )
    from .saml_connections_beta_update_connection_by_id_request_attribute_mapping import (
        SamlConnectionsBetaUpdateConnectionByIdRequestAttributeMapping,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "SamlConnectionsBetaCreateNewConnectionRequestAttributeMapping": ".saml_connections_beta_create_new_connection_request_attribute_mapping",
    "SamlConnectionsBetaCreateNewConnectionRequestProvider": ".saml_connections_beta_create_new_connection_request_provider",
    "SamlConnectionsBetaUpdateConnectionByIdRequestAttributeMapping": ".saml_connections_beta_update_connection_by_id_request_attribute_mapping",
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
    "SamlConnectionsBetaCreateNewConnectionRequestAttributeMapping",
    "SamlConnectionsBetaCreateNewConnectionRequestProvider",
    "SamlConnectionsBetaUpdateConnectionByIdRequestAttributeMapping",
]
