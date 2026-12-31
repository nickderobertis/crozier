



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .runtime_archive_subject_request_subject_kind import RuntimeArchiveSubjectRequestSubjectKind
    from .runtime_archive_subject_response import RuntimeArchiveSubjectResponse
    from .runtime_archive_subject_response_artifact_documents_item import (
        RuntimeArchiveSubjectResponseArtifactDocumentsItem,
    )
    from .runtime_archive_subject_response_artifact_feed_item import RuntimeArchiveSubjectResponseArtifactFeedItem
    from .runtime_archive_subject_response_execution_evidence_item import (
        RuntimeArchiveSubjectResponseExecutionEvidenceItem,
    )
    from .runtime_archive_subject_response_lightning_invoice_bundles_item import (
        RuntimeArchiveSubjectResponseLightningInvoiceBundlesItem,
    )
    from .runtime_create_deal_request_kind import RuntimeCreateDealRequestKind
    from .runtime_create_deal_request_provider import RuntimeCreateDealRequestProvider
    from .runtime_create_deal_request_submission import RuntimeCreateDealRequestSubmission
    from .runtime_create_deal_response import RuntimeCreateDealResponse
    from .runtime_find_invocation_response import RuntimeFindInvocationResponse
    from .runtime_get_deal_response import RuntimeGetDealResponse
_dynamic_imports: typing.Dict[str, str] = {
    "RuntimeArchiveSubjectRequestSubjectKind": ".runtime_archive_subject_request_subject_kind",
    "RuntimeArchiveSubjectResponse": ".runtime_archive_subject_response",
    "RuntimeArchiveSubjectResponseArtifactDocumentsItem": ".runtime_archive_subject_response_artifact_documents_item",
    "RuntimeArchiveSubjectResponseArtifactFeedItem": ".runtime_archive_subject_response_artifact_feed_item",
    "RuntimeArchiveSubjectResponseExecutionEvidenceItem": ".runtime_archive_subject_response_execution_evidence_item",
    "RuntimeArchiveSubjectResponseLightningInvoiceBundlesItem": ".runtime_archive_subject_response_lightning_invoice_bundles_item",
    "RuntimeCreateDealRequestKind": ".runtime_create_deal_request_kind",
    "RuntimeCreateDealRequestProvider": ".runtime_create_deal_request_provider",
    "RuntimeCreateDealRequestSubmission": ".runtime_create_deal_request_submission",
    "RuntimeCreateDealResponse": ".runtime_create_deal_response",
    "RuntimeFindInvocationResponse": ".runtime_find_invocation_response",
    "RuntimeGetDealResponse": ".runtime_get_deal_response",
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
    "RuntimeArchiveSubjectRequestSubjectKind",
    "RuntimeArchiveSubjectResponse",
    "RuntimeArchiveSubjectResponseArtifactDocumentsItem",
    "RuntimeArchiveSubjectResponseArtifactFeedItem",
    "RuntimeArchiveSubjectResponseExecutionEvidenceItem",
    "RuntimeArchiveSubjectResponseLightningInvoiceBundlesItem",
    "RuntimeCreateDealRequestKind",
    "RuntimeCreateDealRequestProvider",
    "RuntimeCreateDealRequestSubmission",
    "RuntimeCreateDealResponse",
    "RuntimeFindInvocationResponse",
    "RuntimeGetDealResponse",
]
