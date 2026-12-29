



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .credential_request_credential_response_encryption import CredentialRequestCredentialResponseEncryption
    from .credential_request_proofs_item import CredentialRequestProofsItem
    from .oid4vci_holder_controller_request_credential_request_authorized import (
        Oid4VciHolderControllerRequestCredentialRequestAuthorized,
    )
    from .oid4vci_issuer_controller_credential_endpoint_response import (
        Oid4VciIssuerControllerCredentialEndpointResponse,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "CredentialRequestCredentialResponseEncryption": ".credential_request_credential_response_encryption",
    "CredentialRequestProofsItem": ".credential_request_proofs_item",
    "Oid4VciHolderControllerRequestCredentialRequestAuthorized": ".oid4vci_holder_controller_request_credential_request_authorized",
    "Oid4VciIssuerControllerCredentialEndpointResponse": ".oid4vci_issuer_controller_credential_endpoint_response",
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
    "CredentialRequestCredentialResponseEncryption",
    "CredentialRequestProofsItem",
    "Oid4VciHolderControllerRequestCredentialRequestAuthorized",
    "Oid4VciIssuerControllerCredentialEndpointResponse",
]
