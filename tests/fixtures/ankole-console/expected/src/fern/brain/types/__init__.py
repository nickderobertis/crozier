



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .brain_contradiction_decide_request_status import BrainContradictionDecideRequestStatus
    from .brain_merge_suggestion_decide_request_decision import BrainMergeSuggestionDecideRequestDecision
    from .brain_search_preview_request_disclosure_mode import BrainSearchPreviewRequestDisclosureMode
    from .brain_source_create_request_kind import BrainSourceCreateRequestKind
    from .brain_suggestion_decide_request_decision import BrainSuggestionDecideRequestDecision
    from .brain_take_resolve_request_resolved_quality import BrainTakeResolveRequestResolvedQuality
_dynamic_imports: typing.Dict[str, str] = {
    "BrainContradictionDecideRequestStatus": ".brain_contradiction_decide_request_status",
    "BrainMergeSuggestionDecideRequestDecision": ".brain_merge_suggestion_decide_request_decision",
    "BrainSearchPreviewRequestDisclosureMode": ".brain_search_preview_request_disclosure_mode",
    "BrainSourceCreateRequestKind": ".brain_source_create_request_kind",
    "BrainSuggestionDecideRequestDecision": ".brain_suggestion_decide_request_decision",
    "BrainTakeResolveRequestResolvedQuality": ".brain_take_resolve_request_resolved_quality",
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
    "BrainContradictionDecideRequestStatus",
    "BrainMergeSuggestionDecideRequestDecision",
    "BrainSearchPreviewRequestDisclosureMode",
    "BrainSourceCreateRequestKind",
    "BrainSuggestionDecideRequestDecision",
    "BrainTakeResolveRequestResolvedQuality",
]
