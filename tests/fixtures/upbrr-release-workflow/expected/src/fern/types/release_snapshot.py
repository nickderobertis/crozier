

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .preparation_diagnostic import PreparationDiagnostic
from .prepared_release import PreparedRelease
from .prepared_release_display import PreparedReleaseDisplay
from .release_fact_instruction_snapshot_ref import ReleaseFactInstructionSnapshotRef
from .release_snapshot_id import ReleaseSnapshotId
from .workflow_fingerprint import WorkflowFingerprint
from .workflow_id import WorkflowId
from .workflow_revision import WorkflowRevision


class ReleaseSnapshot(UniversalBaseModel):
    created_at: typing_extensions.Annotated[str, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    diagnostics: typing.Optional[typing.List[PreparationDiagnostic]] = None
    display: PreparedReleaseDisplay
    fact_instructions: typing_extensions.Annotated[
        ReleaseFactInstructionSnapshotRef,
        FieldMetadata(alias="factInstructions"),
        pydantic.Field(alias="factInstructions"),
    ]
    fingerprint: WorkflowFingerprint
    id: ReleaseSnapshotId
    preparation_fingerprint: typing_extensions.Annotated[
        typing.Optional[WorkflowFingerprint],
        FieldMetadata(alias="preparationFingerprint"),
        pydantic.Field(alias="preparationFingerprint"),
    ] = None
    release: PreparedRelease
    revision: WorkflowRevision
    workflow_id: typing_extensions.Annotated[
        WorkflowId, FieldMetadata(alias="workflowId"), pydantic.Field(alias="workflowId")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
