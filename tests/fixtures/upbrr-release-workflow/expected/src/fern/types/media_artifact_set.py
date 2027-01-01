

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .hosted_image_attempt import HostedImageAttempt
from .media_artifact import MediaArtifact
from .media_artifact_set_id import MediaArtifactSetId
from .release_ref import ReleaseRef
from .release_snapshot_ref import ReleaseSnapshotRef
from .required_action import RequiredAction
from .stage_status import StageStatus
from .tracker_approval_snapshot_ref import TrackerApprovalSnapshotRef
from .tracker_release_projection_set_ref import TrackerReleaseProjectionSetRef
from .workflow_failure import WorkflowFailure
from .workflow_fingerprint import WorkflowFingerprint
from .workflow_id import WorkflowId
from .workflow_revision import WorkflowRevision


class MediaArtifactSet(UniversalBaseModel):
    artifacts: typing.List[MediaArtifact]
    capture_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="captureFingerprint"), pydantic.Field(alias="captureFingerprint")
    ]
    created_at: typing_extensions.Annotated[str, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    failed_hosts: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="failedHosts"), pydantic.Field(alias="failedHosts")
    ] = None
    failures: typing.Optional[typing.List[WorkflowFailure]] = None
    host_attempts: typing_extensions.Annotated[
        typing.Optional[typing.List[HostedImageAttempt]],
        FieldMetadata(alias="hostAttempts"),
        pydantic.Field(alias="hostAttempts"),
    ] = None
    id: MediaArtifactSetId
    image_requirements_prepared: typing_extensions.Annotated[
        bool, FieldMetadata(alias="imageRequirementsPrepared"), pydantic.Field(alias="imageRequirementsPrepared")
    ]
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
    requirements_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint,
        FieldMetadata(alias="requirementsFingerprint"),
        pydantic.Field(alias="requirementsFingerprint"),
    ]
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
