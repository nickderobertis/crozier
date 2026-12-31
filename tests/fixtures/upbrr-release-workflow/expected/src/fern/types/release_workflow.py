

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .description_set_ref import DescriptionSetRef
from .dupe_assessment_ref import DupeAssessmentRef
from .input_readiness_snapshot_ref import InputReadinessSnapshotRef
from .media_artifact_set_ref import MediaArtifactSetRef
from .release_fact_instruction_snapshot_ref import ReleaseFactInstructionSnapshotRef
from .release_snapshot_ref import ReleaseSnapshotRef
from .required_action import RequiredAction
from .submission_exclusion import SubmissionExclusion
from .tracker_approval_snapshot_ref import TrackerApprovalSnapshotRef
from .tracker_catalog_snapshot_ref import TrackerCatalogSnapshotRef
from .tracker_preflight_assessment_ref import TrackerPreflightAssessmentRef
from .tracker_projection_instruction_snapshot_ref import TrackerProjectionInstructionSnapshotRef
from .tracker_release_projection_set_ref import TrackerReleaseProjectionSetRef
from .tracker_runtime_snapshot_ref import TrackerRuntimeSnapshotRef
from .tracker_selection_ref import TrackerSelectionRef
from .upload_dry_run_result_ref import UploadDryRunResultRef
from .upload_result_ref import UploadResultRef
from .workflow_failure import WorkflowFailure
from .workflow_id import WorkflowId
from .workflow_revision import WorkflowRevision
from .workflow_status import WorkflowStatus


class ReleaseWorkflow(UniversalBaseModel):
    created_at: typing_extensions.Annotated[str, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    descriptions: typing.Optional[DescriptionSetRef] = None
    dry_run: typing_extensions.Annotated[
        typing.Optional[UploadDryRunResultRef], FieldMetadata(alias="dryRun"), pydantic.Field(alias="dryRun")
    ] = None
    dupes: typing.Optional[DupeAssessmentRef] = None
    fact_instructions: typing_extensions.Annotated[
        ReleaseFactInstructionSnapshotRef,
        FieldMetadata(alias="factInstructions"),
        pydantic.Field(alias="factInstructions"),
    ]
    failures: typing.Optional[typing.List[WorkflowFailure]] = None
    id: WorkflowId
    input_readiness: typing_extensions.Annotated[
        typing.Optional[InputReadinessSnapshotRef],
        FieldMetadata(alias="inputReadiness"),
        pydantic.Field(alias="inputReadiness"),
    ] = None
    media: typing.Optional[MediaArtifactSetRef] = None
    projection_instructions: typing_extensions.Annotated[
        typing.Optional[TrackerProjectionInstructionSnapshotRef],
        FieldMetadata(alias="projectionInstructions"),
        pydantic.Field(alias="projectionInstructions"),
    ] = None
    release: typing.Optional[ReleaseSnapshotRef] = None
    required_actions: typing_extensions.Annotated[
        typing.Optional[typing.List[RequiredAction]],
        FieldMetadata(alias="requiredActions"),
        pydantic.Field(alias="requiredActions"),
    ] = None
    revision: WorkflowRevision
    selection: typing.Optional[TrackerSelectionRef] = None
    status: WorkflowStatus
    submission_exclusions: typing_extensions.Annotated[
        typing.Optional[typing.List[SubmissionExclusion]],
        FieldMetadata(alias="submissionExclusions"),
        pydantic.Field(alias="submissionExclusions"),
    ] = None
    tracker_approval: typing_extensions.Annotated[
        typing.Optional[TrackerApprovalSnapshotRef],
        FieldMetadata(alias="trackerApproval"),
        pydantic.Field(alias="trackerApproval"),
    ] = None
    tracker_catalog: typing_extensions.Annotated[
        typing.Optional[TrackerCatalogSnapshotRef],
        FieldMetadata(alias="trackerCatalog"),
        pydantic.Field(alias="trackerCatalog"),
    ] = None
    tracker_preflight: typing_extensions.Annotated[
        typing.Optional[TrackerPreflightAssessmentRef],
        FieldMetadata(alias="trackerPreflight"),
        pydantic.Field(alias="trackerPreflight"),
    ] = None
    tracker_projections: typing_extensions.Annotated[
        typing.Optional[TrackerReleaseProjectionSetRef],
        FieldMetadata(alias="trackerProjections"),
        pydantic.Field(alias="trackerProjections"),
    ] = None
    tracker_runtime: typing_extensions.Annotated[
        typing.Optional[TrackerRuntimeSnapshotRef],
        FieldMetadata(alias="trackerRuntime"),
        pydantic.Field(alias="trackerRuntime"),
    ] = None
    updated_at: typing_extensions.Annotated[str, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")]
    upload_result: typing_extensions.Annotated[
        typing.Optional[UploadResultRef], FieldMetadata(alias="uploadResult"), pydantic.Field(alias="uploadResult")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
