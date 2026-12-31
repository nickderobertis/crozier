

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
from .tracker_release_projection_set_ref import TrackerReleaseProjectionSetRef
from .upload_result_id import UploadResultId
from .upload_tracker_result import UploadTrackerResult
from .workflow_fingerprint import WorkflowFingerprint
from .workflow_id import WorkflowId
from .workflow_revision import WorkflowRevision


class UploadResult(UniversalBaseModel):
    created_at: typing_extensions.Annotated[str, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    descriptions: DescriptionSetRef
    dupes: DupeAssessmentRef
    id: UploadResultId
    input_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="inputFingerprint"), pydantic.Field(alias="inputFingerprint")
    ]
    media: MediaArtifactSetRef
    projection_set: typing_extensions.Annotated[
        TrackerReleaseProjectionSetRef, FieldMetadata(alias="projectionSet"), pydantic.Field(alias="projectionSet")
    ]
    results: typing.List[UploadTrackerResult]
    revision: WorkflowRevision
    status: StageStatus
    tracker_approval: typing_extensions.Annotated[
        typing.Optional[TrackerApprovalSnapshotRef],
        FieldMetadata(alias="trackerApproval"),
        pydantic.Field(alias="trackerApproval"),
    ] = None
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
