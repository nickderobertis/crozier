

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .runtime_archive_subject_response_artifact_documents_item import RuntimeArchiveSubjectResponseArtifactDocumentsItem
from .runtime_archive_subject_response_artifact_feed_item import RuntimeArchiveSubjectResponseArtifactFeedItem
from .runtime_archive_subject_response_execution_evidence_item import RuntimeArchiveSubjectResponseExecutionEvidenceItem
from .runtime_archive_subject_response_lightning_invoice_bundles_item import (
    RuntimeArchiveSubjectResponseLightningInvoiceBundlesItem,
)


class RuntimeArchiveSubjectResponse(UniversalBaseModel):
    schema_version: str
    export_type: str
    subject_kind: str
    subject_id: str
    exported_at: int
    artifact_documents: typing.List[RuntimeArchiveSubjectResponseArtifactDocumentsItem]
    artifact_feed: typing.List[RuntimeArchiveSubjectResponseArtifactFeedItem]
    execution_evidence: typing.List[RuntimeArchiveSubjectResponseExecutionEvidenceItem]
    lightning_invoice_bundles: typing.List[RuntimeArchiveSubjectResponseLightningInvoiceBundlesItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
