

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .correction_field_ref import CorrectionFieldRef
from .release_fact_instruction_snapshot_id import ReleaseFactInstructionSnapshotId
from .release_fact_instructions import ReleaseFactInstructions
from .workflow_fingerprint import WorkflowFingerprint
from .workflow_id import WorkflowId
from .workflow_revision import WorkflowRevision


class ReleaseFactInstructionSnapshot(UniversalBaseModel):
    correction_revision: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="correctionRevision"), pydantic.Field(alias="correctionRevision")
    ] = None
    created_at: typing_extensions.Annotated[str, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    explicit_correction_fields: typing_extensions.Annotated[
        typing.Optional[typing.List[CorrectionFieldRef]],
        FieldMetadata(alias="explicitCorrectionFields"),
        pydantic.Field(alias="explicitCorrectionFields"),
    ] = None
    fingerprint: WorkflowFingerprint
    id: ReleaseFactInstructionSnapshotId
    instructions: ReleaseFactInstructions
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
