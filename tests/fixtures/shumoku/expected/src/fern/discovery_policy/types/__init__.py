



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .delete_topologies_by_id_discovery_policy_exclusions_response import (
        DeleteTopologiesByIdDiscoveryPolicyExclusionsResponse,
    )
    from .delete_topologies_by_id_discovery_policy_exclusions_response_exclusions_item import (
        DeleteTopologiesByIdDiscoveryPolicyExclusionsResponseExclusionsItem,
    )
    from .patch_topologies_by_id_discovery_policy_request_attachments_item import (
        PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem,
        PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem_Access,
        PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem_Policy,
    )
    from .patch_topologies_by_id_discovery_policy_request_attachments_item_access import (
        PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemAccess,
    )
    from .patch_topologies_by_id_discovery_policy_request_attachments_item_access_protocol import (
        PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemAccessProtocol,
    )
    from .patch_topologies_by_id_discovery_policy_request_attachments_item_policy import (
        PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemPolicy,
    )
    from .patch_topologies_by_id_discovery_policy_request_attachments_item_policy_mode import (
        PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemPolicyMode,
    )
    from .patch_topologies_by_id_discovery_policy_request_scope import PatchTopologiesByIdDiscoveryPolicyRequestScope
    from .patch_topologies_by_id_discovery_policy_response import PatchTopologiesByIdDiscoveryPolicyResponse
    from .patch_topologies_by_id_discovery_policy_response_effective import (
        PatchTopologiesByIdDiscoveryPolicyResponseEffective,
    )
    from .patch_topologies_by_id_discovery_policy_response_effective_mode import (
        PatchTopologiesByIdDiscoveryPolicyResponseEffectiveMode,
    )
    from .patch_topologies_by_id_discovery_policy_response_effective_source import (
        PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSource,
    )
    from .patch_topologies_by_id_discovery_policy_response_effective_source_community import (
        PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceCommunity,
    )
    from .patch_topologies_by_id_discovery_policy_response_effective_source_interval_ms import (
        PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceIntervalMs,
    )
    from .patch_topologies_by_id_discovery_policy_response_effective_source_mode import (
        PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceMode,
    )
    from .post_topologies_by_id_discovery_policy_exclusions_response import (
        PostTopologiesByIdDiscoveryPolicyExclusionsResponse,
    )
    from .post_topologies_by_id_discovery_policy_exclusions_response_exclusions_item import (
        PostTopologiesByIdDiscoveryPolicyExclusionsResponseExclusionsItem,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "DeleteTopologiesByIdDiscoveryPolicyExclusionsResponse": ".delete_topologies_by_id_discovery_policy_exclusions_response",
    "DeleteTopologiesByIdDiscoveryPolicyExclusionsResponseExclusionsItem": ".delete_topologies_by_id_discovery_policy_exclusions_response_exclusions_item",
    "PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem": ".patch_topologies_by_id_discovery_policy_request_attachments_item",
    "PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemAccess": ".patch_topologies_by_id_discovery_policy_request_attachments_item_access",
    "PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemAccessProtocol": ".patch_topologies_by_id_discovery_policy_request_attachments_item_access_protocol",
    "PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemPolicy": ".patch_topologies_by_id_discovery_policy_request_attachments_item_policy",
    "PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemPolicyMode": ".patch_topologies_by_id_discovery_policy_request_attachments_item_policy_mode",
    "PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem_Access": ".patch_topologies_by_id_discovery_policy_request_attachments_item",
    "PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem_Policy": ".patch_topologies_by_id_discovery_policy_request_attachments_item",
    "PatchTopologiesByIdDiscoveryPolicyRequestScope": ".patch_topologies_by_id_discovery_policy_request_scope",
    "PatchTopologiesByIdDiscoveryPolicyResponse": ".patch_topologies_by_id_discovery_policy_response",
    "PatchTopologiesByIdDiscoveryPolicyResponseEffective": ".patch_topologies_by_id_discovery_policy_response_effective",
    "PatchTopologiesByIdDiscoveryPolicyResponseEffectiveMode": ".patch_topologies_by_id_discovery_policy_response_effective_mode",
    "PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSource": ".patch_topologies_by_id_discovery_policy_response_effective_source",
    "PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceCommunity": ".patch_topologies_by_id_discovery_policy_response_effective_source_community",
    "PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceIntervalMs": ".patch_topologies_by_id_discovery_policy_response_effective_source_interval_ms",
    "PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceMode": ".patch_topologies_by_id_discovery_policy_response_effective_source_mode",
    "PostTopologiesByIdDiscoveryPolicyExclusionsResponse": ".post_topologies_by_id_discovery_policy_exclusions_response",
    "PostTopologiesByIdDiscoveryPolicyExclusionsResponseExclusionsItem": ".post_topologies_by_id_discovery_policy_exclusions_response_exclusions_item",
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
    "DeleteTopologiesByIdDiscoveryPolicyExclusionsResponse",
    "DeleteTopologiesByIdDiscoveryPolicyExclusionsResponseExclusionsItem",
    "PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem",
    "PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemAccess",
    "PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemAccessProtocol",
    "PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemPolicy",
    "PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemPolicyMode",
    "PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem_Access",
    "PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem_Policy",
    "PatchTopologiesByIdDiscoveryPolicyRequestScope",
    "PatchTopologiesByIdDiscoveryPolicyResponse",
    "PatchTopologiesByIdDiscoveryPolicyResponseEffective",
    "PatchTopologiesByIdDiscoveryPolicyResponseEffectiveMode",
    "PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSource",
    "PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceCommunity",
    "PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceIntervalMs",
    "PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceMode",
    "PostTopologiesByIdDiscoveryPolicyExclusionsResponse",
    "PostTopologiesByIdDiscoveryPolicyExclusionsResponseExclusionsItem",
]
