

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .description_set_ref import DescriptionSetRef
from .dupe_assessment_ref import DupeAssessmentRef
from .media_artifact_set_ref import MediaArtifactSetRef
from .stage_status import StageStatus
from .tracker_approval_snapshot_ref import TrackerApprovalSnapshotRef
from .tracker_dry_run_report import TrackerDryRunReport
from .tracker_id import TrackerId
from .tracker_release_projection_set_ref import TrackerReleaseProjectionSetRef
from .upload_dry_run_result_id import UploadDryRunResultId
from .workflow_fingerprint import WorkflowFingerprint
from .workflow_id import WorkflowId
from .workflow_revision import WorkflowRevision


class UploadDryRunResult(UniversalBaseModel):
    created_at: typing_extensions.Annotated[str, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    descriptions: DescriptionSetRef
    dupes: DupeAssessmentRef
    failed_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="failedCount"), pydantic.Field(alias="failedCount")
    ]
    id: UploadDryRunResultId
    input_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="inputFingerprint"), pydantic.Field(alias="inputFingerprint")
    ]
    media: MediaArtifactSetRef
    no_seed: typing_extensions.Annotated[bool, FieldMetadata(alias="noSeed"), pydantic.Field(alias="noSeed")]
    projection_set: typing_extensions.Annotated[
        TrackerReleaseProjectionSetRef, FieldMetadata(alias="projectionSet"), pydantic.Field(alias="projectionSet")
    ]
    reports: typing.List[TrackerDryRunReport]
    revision: WorkflowRevision
    skipped_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="skippedCount"), pydantic.Field(alias="skippedCount")
    ]
    status: StageStatus
    succeeded_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="succeededCount"), pydantic.Field(alias="succeededCount")
    ]
    tracker_approval: typing_extensions.Annotated[
        typing.Optional[TrackerApprovalSnapshotRef],
        FieldMetadata(alias="trackerApproval"),
        pydantic.Field(alias="trackerApproval"),
    ] = None
    tracker_ids: typing_extensions.Annotated[
        typing.List[TrackerId], FieldMetadata(alias="trackerIds"), pydantic.Field(alias="trackerIds")
    ]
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
