

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .release_ref import ReleaseRef
from .release_snapshot_ref import ReleaseSnapshotRef
from .required_action import RequiredAction
from .stage_status import StageStatus
from .tracker_catalog_snapshot_ref import TrackerCatalogSnapshotRef
from .tracker_preflight_assessment_ref import TrackerPreflightAssessmentRef
from .tracker_projection_instruction_snapshot_ref import TrackerProjectionInstructionSnapshotRef
from .tracker_release_projection import TrackerReleaseProjection
from .tracker_release_projection_set_id import TrackerReleaseProjectionSetId
from .tracker_runtime_snapshot_ref import TrackerRuntimeSnapshotRef
from .tracker_selection_ref import TrackerSelectionRef
from .workflow_execution_mode import WorkflowExecutionMode
from .workflow_failure import WorkflowFailure
from .workflow_fingerprint import WorkflowFingerprint
from .workflow_id import WorkflowId
from .workflow_revision import WorkflowRevision


class TrackerReleaseProjectionSet(UniversalBaseModel):
    catalog: TrackerCatalogSnapshotRef
    created_at: typing_extensions.Annotated[str, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    execution_mode: typing_extensions.Annotated[
        typing.Optional[WorkflowExecutionMode],
        FieldMetadata(alias="executionMode"),
        pydantic.Field(alias="executionMode"),
    ] = None
    failures: typing.Optional[typing.List[WorkflowFailure]] = None
    id: TrackerReleaseProjectionSetId
    input_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="inputFingerprint"), pydantic.Field(alias="inputFingerprint")
    ]
    instructions: typing.Optional[TrackerProjectionInstructionSnapshotRef] = None
    policy_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="policyFingerprint"), pydantic.Field(alias="policyFingerprint")
    ]
    preflight: typing.Optional[TrackerPreflightAssessmentRef] = None
    projections: typing.List[TrackerReleaseProjection]
    release: ReleaseSnapshotRef
    release_ref: typing_extensions.Annotated[
        ReleaseRef, FieldMetadata(alias="releaseRef"), pydantic.Field(alias="releaseRef")
    ]
    required_actions: typing_extensions.Annotated[
        typing.Optional[typing.List[RequiredAction]],
        FieldMetadata(alias="requiredActions"),
        pydantic.Field(alias="requiredActions"),
    ] = None
    revision: WorkflowRevision
    runtime: TrackerRuntimeSnapshotRef
    selection: TrackerSelectionRef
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
