



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        DeleteTopologiesByIdDiscoveryPolicyExclusionsResponse,
        DeleteTopologiesByIdDiscoveryPolicyExclusionsResponseExclusionsItem,
        PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem,
        PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemAccess,
        PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemAccessProtocol,
        PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemPolicy,
        PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemPolicyMode,
        PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem_Access,
        PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem_Policy,
        PatchTopologiesByIdDiscoveryPolicyRequestScope,
        PatchTopologiesByIdDiscoveryPolicyResponse,
        PatchTopologiesByIdDiscoveryPolicyResponseEffective,
        PatchTopologiesByIdDiscoveryPolicyResponseEffectiveMode,
        PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSource,
        PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceCommunity,
        PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceIntervalMs,
        PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceMode,
        PostTopologiesByIdDiscoveryPolicyExclusionsResponse,
        PostTopologiesByIdDiscoveryPolicyExclusionsResponseExclusionsItem,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "DeleteTopologiesByIdDiscoveryPolicyExclusionsResponse": ".types",
    "DeleteTopologiesByIdDiscoveryPolicyExclusionsResponseExclusionsItem": ".types",
    "PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem": ".types",
    "PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemAccess": ".types",
    "PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemAccessProtocol": ".types",
    "PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemPolicy": ".types",
    "PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemPolicyMode": ".types",
    "PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem_Access": ".types",
    "PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItem_Policy": ".types",
    "PatchTopologiesByIdDiscoveryPolicyRequestScope": ".types",
    "PatchTopologiesByIdDiscoveryPolicyResponse": ".types",
    "PatchTopologiesByIdDiscoveryPolicyResponseEffective": ".types",
    "PatchTopologiesByIdDiscoveryPolicyResponseEffectiveMode": ".types",
    "PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSource": ".types",
    "PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceCommunity": ".types",
    "PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceIntervalMs": ".types",
    "PatchTopologiesByIdDiscoveryPolicyResponseEffectiveSourceMode": ".types",
    "PostTopologiesByIdDiscoveryPolicyExclusionsResponse": ".types",
    "PostTopologiesByIdDiscoveryPolicyExclusionsResponseExclusionsItem": ".types",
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
