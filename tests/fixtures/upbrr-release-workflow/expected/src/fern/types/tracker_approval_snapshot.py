

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .dupe_assessment_ref import DupeAssessmentRef
from .release_snapshot_ref import ReleaseSnapshotRef
from .tracker_approval_snapshot_id import TrackerApprovalSnapshotId
from .tracker_id import TrackerId
from .tracker_preflight_assessment_ref import TrackerPreflightAssessmentRef
from .tracker_release_projection_set_ref import TrackerReleaseProjectionSetRef
from .tracker_selection_ref import TrackerSelectionRef
from .workflow_fingerprint import WorkflowFingerprint
from .workflow_id import WorkflowId
from .workflow_revision import WorkflowRevision


class TrackerApprovalSnapshot(UniversalBaseModel):
    approved_tracker_ids: typing_extensions.Annotated[
        typing.List[TrackerId], FieldMetadata(alias="approvedTrackerIds"), pydantic.Field(alias="approvedTrackerIds")
    ]
    candidate_tracker_ids: typing_extensions.Annotated[
        typing.List[TrackerId], FieldMetadata(alias="candidateTrackerIds"), pydantic.Field(alias="candidateTrackerIds")
    ]
    created_at: typing_extensions.Annotated[str, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    dupes: DupeAssessmentRef
    id: TrackerApprovalSnapshotId
    input_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="inputFingerprint"), pydantic.Field(alias="inputFingerprint")
    ]
    preflight: TrackerPreflightAssessmentRef
    projection_set: typing_extensions.Annotated[
        TrackerReleaseProjectionSetRef, FieldMetadata(alias="projectionSet"), pydantic.Field(alias="projectionSet")
    ]
    release: ReleaseSnapshotRef
    revision: WorkflowRevision
    selection: TrackerSelectionRef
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
