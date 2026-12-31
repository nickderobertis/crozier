



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        CapabilityContractView,
        CapabilityVersionPolicy,
        CapabilityVersionPolicyAllowedVersionsItem,
        CapabilityVersionPolicyAllowedVersionsItemStatus,
        CapabilityVersionPolicyDefaultStrategy,
        CapabilityVersionPolicyDeprecationPolicy,
        CreateCapabilityContractRequest,
        ErrorResponse,
        ErrorTaxonomyEntry,
        ErrorTaxonomyEntrySeverity,
        ErrorTaxonomyEntryStage,
        IoSchemaDescriptor,
        IoSchemaDescriptorDirection,
        IoSchemaDescriptorFormat,
        LifecycleState,
        ListCapabilitiesResponse,
        ListTransportProfilesResponse,
        TransportKind,
        TransportPreference,
        TransportPreferenceMode,
        TransportProfile,
        TransportProfileMode,
        TransportProfileRetry,
        UpdateCapabilityContractRequest,
    )
    from .errors import BadRequestError, ConflictError, NotFoundError, UnauthorizedError
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "CapabilityContractView": ".types",
    "CapabilityVersionPolicy": ".types",
    "CapabilityVersionPolicyAllowedVersionsItem": ".types",
    "CapabilityVersionPolicyAllowedVersionsItemStatus": ".types",
    "CapabilityVersionPolicyDefaultStrategy": ".types",
    "CapabilityVersionPolicyDeprecationPolicy": ".types",
    "ConflictError": ".errors",
    "CreateCapabilityContractRequest": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "ErrorResponse": ".types",
    "ErrorTaxonomyEntry": ".types",
    "ErrorTaxonomyEntrySeverity": ".types",
    "ErrorTaxonomyEntryStage": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "IoSchemaDescriptor": ".types",
    "IoSchemaDescriptorDirection": ".types",
    "IoSchemaDescriptorFormat": ".types",
    "LifecycleState": ".types",
    "ListCapabilitiesResponse": ".types",
    "ListTransportProfilesResponse": ".types",
    "NotFoundError": ".errors",
    "TransportKind": ".types",
    "TransportPreference": ".types",
    "TransportPreferenceMode": ".types",
    "TransportProfile": ".types",
    "TransportProfileMode": ".types",
    "TransportProfileRetry": ".types",
    "UnauthorizedError": ".errors",
    "UpdateCapabilityContractRequest": ".types",
    "__version__": ".version",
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
    "AsyncFernApi",
    "BadRequestError",
    "CapabilityContractView",
    "CapabilityVersionPolicy",
    "CapabilityVersionPolicyAllowedVersionsItem",
    "CapabilityVersionPolicyAllowedVersionsItemStatus",
    "CapabilityVersionPolicyDefaultStrategy",
    "CapabilityVersionPolicyDeprecationPolicy",
    "ConflictError",
    "CreateCapabilityContractRequest",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "ErrorResponse",
    "ErrorTaxonomyEntry",
    "ErrorTaxonomyEntrySeverity",
    "ErrorTaxonomyEntryStage",
    "FernApi",
    "FernApiEnvironment",
    "IoSchemaDescriptor",
    "IoSchemaDescriptorDirection",
    "IoSchemaDescriptorFormat",
    "LifecycleState",
    "ListCapabilitiesResponse",
    "ListTransportProfilesResponse",
    "NotFoundError",
    "TransportKind",
    "TransportPreference",
    "TransportPreferenceMode",
    "TransportProfile",
    "TransportProfileMode",
    "TransportProfileRetry",
    "UnauthorizedError",
    "UpdateCapabilityContractRequest",
    "__version__",
]
