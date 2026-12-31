

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .media_artifact import MediaArtifact
from .media_capture_requirement import MediaCaptureRequirement
from .media_disc_plan import MediaDiscPlan
from .media_plan_id import MediaPlanId
from .release_snapshot_ref import ReleaseSnapshotRef
from .screenshot_selection import ScreenshotSelection
from .tracker_release_projection_set_ref import TrackerReleaseProjectionSetRef
from .workflow_id import WorkflowId
from .workflow_revision import WorkflowRevision


class MediaPlan(UniversalBaseModel):
    created_at: typing_extensions.Annotated[str, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    disc_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="discType"), pydantic.Field(alias="discType")
    ] = None
    discs: typing.Optional[typing.List[MediaDiscPlan]] = None
    duration_seconds: typing_extensions.Annotated[
        float, FieldMetadata(alias="durationSeconds"), pydantic.Field(alias="durationSeconds")
    ]
    existing_artifacts: typing_extensions.Annotated[
        typing.Optional[typing.List[MediaArtifact]],
        FieldMetadata(alias="existingArtifacts"),
        pydantic.Field(alias="existingArtifacts"),
    ] = None
    frame_rate: typing_extensions.Annotated[float, FieldMetadata(alias="frameRate"), pydantic.Field(alias="frameRate")]
    id: MediaPlanId
    projection_set: typing_extensions.Annotated[
        TrackerReleaseProjectionSetRef, FieldMetadata(alias="projectionSet"), pydantic.Field(alias="projectionSet")
    ]
    release: ReleaseSnapshotRef
    requirements: typing.Optional[typing.List[MediaCaptureRequirement]] = None
    revision: WorkflowRevision
    suggested_selections: typing_extensions.Annotated[
        typing.Optional[typing.List[ScreenshotSelection]],
        FieldMetadata(alias="suggestedSelections"),
        pydantic.Field(alias="suggestedSelections"),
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
