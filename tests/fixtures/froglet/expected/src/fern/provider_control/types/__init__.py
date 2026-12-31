



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .managed_publication_registration_status import ManagedPublicationRegistrationStatus
    from .provider_control_publish_artifact_request_mode import ProviderControlPublishArtifactRequestMode
    from .provider_control_publish_artifact_request_publication_state import (
        ProviderControlPublishArtifactRequestPublicationState,
    )
    from .provider_control_publish_artifact_request_schema_version import (
        ProviderControlPublishArtifactRequestSchemaVersion,
    )
    from .provider_safeguard_status_response import ProviderSafeguardStatusResponse
    from .publication_canary_request_v1schema_version import PublicationCanaryRequestV1SchemaVersion
_dynamic_imports: typing.Dict[str, str] = {
    "ManagedPublicationRegistrationStatus": ".managed_publication_registration_status",
    "ProviderControlPublishArtifactRequestMode": ".provider_control_publish_artifact_request_mode",
    "ProviderControlPublishArtifactRequestPublicationState": ".provider_control_publish_artifact_request_publication_state",
    "ProviderControlPublishArtifactRequestSchemaVersion": ".provider_control_publish_artifact_request_schema_version",
    "ProviderSafeguardStatusResponse": ".provider_safeguard_status_response",
    "PublicationCanaryRequestV1SchemaVersion": ".publication_canary_request_v1schema_version",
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
    "ManagedPublicationRegistrationStatus",
    "ProviderControlPublishArtifactRequestMode",
    "ProviderControlPublishArtifactRequestPublicationState",
    "ProviderControlPublishArtifactRequestSchemaVersion",
    "ProviderSafeguardStatusResponse",
    "PublicationCanaryRequestV1SchemaVersion",
]
