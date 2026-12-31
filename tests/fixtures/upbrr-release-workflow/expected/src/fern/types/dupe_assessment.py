

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .dupe_assessment_id import DupeAssessmentId
from .release_ref import ReleaseRef
from .release_snapshot_ref import ReleaseSnapshotRef
from .stage_status import StageStatus
from .tracker_dupe_assessment import TrackerDupeAssessment
from .tracker_preflight_assessment_ref import TrackerPreflightAssessmentRef
from .tracker_release_projection_set_ref import TrackerReleaseProjectionSetRef
from .tracker_selection_ref import TrackerSelectionRef
from .workflow_fingerprint import WorkflowFingerprint
from .workflow_id import WorkflowId
from .workflow_revision import WorkflowRevision


class DupeAssessment(UniversalBaseModel):
    check_ordinal: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="checkOrdinal"), pydantic.Field(alias="checkOrdinal")
    ] = None
    created_at: typing_extensions.Annotated[str, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    expires_at: typing_extensions.Annotated[str, FieldMetadata(alias="expiresAt"), pydantic.Field(alias="expiresAt")]
    id: DupeAssessmentId
    input_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="inputFingerprint"), pydantic.Field(alias="inputFingerprint")
    ]
    preflight: typing.Optional[TrackerPreflightAssessmentRef] = None
    projection_set: typing_extensions.Annotated[
        TrackerReleaseProjectionSetRef, FieldMetadata(alias="projectionSet"), pydantic.Field(alias="projectionSet")
    ]
    release: ReleaseSnapshotRef
    release_ref: typing_extensions.Annotated[
        ReleaseRef, FieldMetadata(alias="releaseRef"), pydantic.Field(alias="releaseRef")
    ]
    results: typing.List[TrackerDupeAssessment]
    revision: WorkflowRevision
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
