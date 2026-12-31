

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .input_readiness_field_outcome import InputReadinessFieldOutcome
from .input_readiness_snapshot_id import InputReadinessSnapshotId
from .release_fact_instruction_snapshot_ref import ReleaseFactInstructionSnapshotRef
from .release_ref import ReleaseRef
from .required_action import RequiredAction
from .stage_status import StageStatus
from .tracker_id import TrackerId
from .tracker_questionnaire import TrackerQuestionnaire
from .workflow_fingerprint import WorkflowFingerprint
from .workflow_id import WorkflowId
from .workflow_revision import WorkflowRevision


class InputReadinessSnapshot(UniversalBaseModel):
    correction_revision: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="correctionRevision"), pydantic.Field(alias="correctionRevision")
    ] = None
    created_at: typing_extensions.Annotated[str, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    fact_instructions: typing_extensions.Annotated[
        ReleaseFactInstructionSnapshotRef,
        FieldMetadata(alias="factInstructions"),
        pydantic.Field(alias="factInstructions"),
    ]
    fields: typing.Optional[typing.List[InputReadinessFieldOutcome]] = None
    id: InputReadinessSnapshotId
    release: ReleaseRef
    required_actions: typing_extensions.Annotated[
        typing.Optional[typing.List[RequiredAction]],
        FieldMetadata(alias="requiredActions"),
        pydantic.Field(alias="requiredActions"),
    ] = None
    requirements_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint,
        FieldMetadata(alias="requirementsFingerprint"),
        pydantic.Field(alias="requirementsFingerprint"),
    ]
    revision: WorkflowRevision
    schemas: typing.Optional[typing.List[TrackerQuestionnaire]] = None
    selected_tracker_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[TrackerId]],
        FieldMetadata(alias="selectedTrackerIds"),
        pydantic.Field(alias="selectedTrackerIds"),
    ] = None
    status: StageStatus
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
