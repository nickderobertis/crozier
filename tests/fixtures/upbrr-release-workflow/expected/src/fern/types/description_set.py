

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .description_set_id import DescriptionSetId
from .description_tracker_result import DescriptionTrackerResult
from .media_artifact_set_ref import MediaArtifactSetRef
from .release_ref import ReleaseRef
from .release_snapshot_ref import ReleaseSnapshotRef
from .rendered_description import RenderedDescription
from .required_action import RequiredAction
from .stage_status import StageStatus
from .tracker_approval_snapshot_ref import TrackerApprovalSnapshotRef
from .tracker_release_projection_set_ref import TrackerReleaseProjectionSetRef
from .workflow_failure import WorkflowFailure
from .workflow_fingerprint import WorkflowFingerprint
from .workflow_id import WorkflowId
from .workflow_revision import WorkflowRevision


class DescriptionSet(UniversalBaseModel):
    created_at: typing_extensions.Annotated[str, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    descriptions: typing.List[RenderedDescription]
    failures: typing.Optional[typing.List[WorkflowFailure]] = None
    id: DescriptionSetId
    input_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="inputFingerprint"), pydantic.Field(alias="inputFingerprint")
    ]
    media: typing.Optional[MediaArtifactSetRef] = None
    projection_set: typing_extensions.Annotated[
        TrackerReleaseProjectionSetRef, FieldMetadata(alias="projectionSet"), pydantic.Field(alias="projectionSet")
    ]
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
    status: StageStatus
    template_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="templateFingerprint"), pydantic.Field(alias="templateFingerprint")
    ]
    tracker_approval: typing_extensions.Annotated[
        typing.Optional[TrackerApprovalSnapshotRef],
        FieldMetadata(alias="trackerApproval"),
        pydantic.Field(alias="trackerApproval"),
    ] = None
    tracker_results: typing_extensions.Annotated[
        typing.Optional[typing.List[DescriptionTrackerResult]],
        FieldMetadata(alias="trackerResults"),
        pydantic.Field(alias="trackerResults"),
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
