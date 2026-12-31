



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .capability_contract_view import CapabilityContractView
    from .capability_version_policy import CapabilityVersionPolicy
    from .capability_version_policy_allowed_versions_item import CapabilityVersionPolicyAllowedVersionsItem
    from .capability_version_policy_allowed_versions_item_status import CapabilityVersionPolicyAllowedVersionsItemStatus
    from .capability_version_policy_default_strategy import CapabilityVersionPolicyDefaultStrategy
    from .capability_version_policy_deprecation_policy import CapabilityVersionPolicyDeprecationPolicy
    from .create_capability_contract_request import CreateCapabilityContractRequest
    from .error_response import ErrorResponse
    from .error_taxonomy_entry import ErrorTaxonomyEntry
    from .error_taxonomy_entry_severity import ErrorTaxonomyEntrySeverity
    from .error_taxonomy_entry_stage import ErrorTaxonomyEntryStage
    from .io_schema_descriptor import IoSchemaDescriptor
    from .io_schema_descriptor_direction import IoSchemaDescriptorDirection
    from .io_schema_descriptor_format import IoSchemaDescriptorFormat
    from .lifecycle_state import LifecycleState
    from .list_capabilities_response import ListCapabilitiesResponse
    from .list_transport_profiles_response import ListTransportProfilesResponse
    from .transport_kind import TransportKind
    from .transport_preference import TransportPreference
    from .transport_preference_mode import TransportPreferenceMode
    from .transport_profile import TransportProfile
    from .transport_profile_mode import TransportProfileMode
    from .transport_profile_retry import TransportProfileRetry
    from .update_capability_contract_request import UpdateCapabilityContractRequest
_dynamic_imports: typing.Dict[str, str] = {
    "CapabilityContractView": ".capability_contract_view",
    "CapabilityVersionPolicy": ".capability_version_policy",
    "CapabilityVersionPolicyAllowedVersionsItem": ".capability_version_policy_allowed_versions_item",
    "CapabilityVersionPolicyAllowedVersionsItemStatus": ".capability_version_policy_allowed_versions_item_status",
    "CapabilityVersionPolicyDefaultStrategy": ".capability_version_policy_default_strategy",
    "CapabilityVersionPolicyDeprecationPolicy": ".capability_version_policy_deprecation_policy",
    "CreateCapabilityContractRequest": ".create_capability_contract_request",
    "ErrorResponse": ".error_response",
    "ErrorTaxonomyEntry": ".error_taxonomy_entry",
    "ErrorTaxonomyEntrySeverity": ".error_taxonomy_entry_severity",
    "ErrorTaxonomyEntryStage": ".error_taxonomy_entry_stage",
    "IoSchemaDescriptor": ".io_schema_descriptor",
    "IoSchemaDescriptorDirection": ".io_schema_descriptor_direction",
    "IoSchemaDescriptorFormat": ".io_schema_descriptor_format",
    "LifecycleState": ".lifecycle_state",
    "ListCapabilitiesResponse": ".list_capabilities_response",
    "ListTransportProfilesResponse": ".list_transport_profiles_response",
    "TransportKind": ".transport_kind",
    "TransportPreference": ".transport_preference",
    "TransportPreferenceMode": ".transport_preference_mode",
    "TransportProfile": ".transport_profile",
    "TransportProfileMode": ".transport_profile_mode",
    "TransportProfileRetry": ".transport_profile_retry",
    "UpdateCapabilityContractRequest": ".update_capability_contract_request",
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
    "CapabilityContractView",
    "CapabilityVersionPolicy",
    "CapabilityVersionPolicyAllowedVersionsItem",
    "CapabilityVersionPolicyAllowedVersionsItemStatus",
    "CapabilityVersionPolicyDefaultStrategy",
    "CapabilityVersionPolicyDeprecationPolicy",
    "CreateCapabilityContractRequest",
    "ErrorResponse",
    "ErrorTaxonomyEntry",
    "ErrorTaxonomyEntrySeverity",
    "ErrorTaxonomyEntryStage",
    "IoSchemaDescriptor",
    "IoSchemaDescriptorDirection",
    "IoSchemaDescriptorFormat",
    "LifecycleState",
    "ListCapabilitiesResponse",
    "ListTransportProfilesResponse",
    "TransportKind",
    "TransportPreference",
    "TransportPreferenceMode",
    "TransportProfile",
    "TransportProfileMode",
    "TransportProfileRetry",
    "UpdateCapabilityContractRequest",
]
